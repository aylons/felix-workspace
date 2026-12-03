#!/usr/bin/env python3
"""
procedures/add_service.py — OCI + Cloudflare service addition procedure for cloud-ops.

Conforms to SPEC-add-service.md.
Single write path for adding ingress firewall rules and DNS records.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

import oci

# Constants (verified live 2026-11-17)
REGION = "us-chicago-1"
SECLIST_ID = "ocid1.securitylist.oc1.us-chicago-1.aaaaaaaaz35rwi4yqbwnrpzhrt5a6xctwdrivkkje37663wortbmhcw56j4a"
VCN_ID = "ocid1.vcn.oc1.us-chicago-1.amaaaaaapfuwngqajlprys4uk6fpcrnyrzbbutymk33tde4w3mjgql4gnyqq"
PUBLIC_IP = "207.211.188.207"
ZONES = {
    "aylons.com": "a77301dbaefcb7bd13100dad984e9ff1",
    "aylons.com.br": "c56ad81ddcc955af2fcf72c797d2033b"
}
CF_TOKEN_PATH = "/etc/cloud-ops/cloudflare.token"
PLANS_DIR = "/var/lib/cloud-ops/plans"
APPROVALS_DIR = "/var/lib/cloud-ops/approvals"
LOG_DIR = "/var/log/cloud-ops"
CF_API_BASE = "https://api.cloudflare.com/client/v4"

ALLOWED_PROXIED_PORTS = {80, 443, 8080, 8443}


# ==============================================================================
# Pure functions (unit-tested)
# ==============================================================================

def validate_name(name: str) -> None:
    """
    Validates service name: single DNS label (a-z0-9-), 1-63 chars,
    starts and ends with alphanumeric.
    """
    if not isinstance(name, str):
        raise ValueError("Service name must be a string")
    if not (1 <= len(name) <= 63):
        raise ValueError(f"Service name length must be 1-63 characters, got {len(name)}")
    if not re.fullmatch(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$", name):
        raise ValueError(f"Invalid service name '{name}': must be a single DNS label (a-z0-9-)")


def parse_ports(spec) -> list[tuple[int, int, str]]:
    """
    Parses port specification into list of (port_start, port_end, protocol).
    Raises ValueError on bad input.
    """
    if spec is None:
        raise ValueError("Port spec cannot be None")

    if isinstance(spec, str):
        spec = spec.strip()
        if not spec:
            raise ValueError("Empty port spec")
        raw_items = [p.strip() for p in spec.split(",")]
    elif isinstance(spec, (list, tuple)):
        if not spec:
            raise ValueError("Empty port list")
        raw_items = []
        for item in spec:
            if not isinstance(item, str):
                raise ValueError(f"Port item must be a string, got {type(item)}")
            for sub in item.split(","):
                s = sub.strip()
                if s:
                    raw_items.append(s)
                else:
                    raise ValueError("Empty port item in list")
    else:
        raise ValueError(f"Invalid type for port spec: {type(spec)}")

    if not raw_items:
        raise ValueError("No ports specified")

    parsed = []
    for item in raw_items:
        if not item:
            raise ValueError("Empty port entry")
        if "/" not in item:
            raise ValueError(f"Missing protocol delimiter '/' in: {item}")

        parts = item.split("/")
        if len(parts) != 2:
            raise ValueError(f"Invalid port format: {item}")

        port_part = parts[0].strip()
        proto_part = parts[1].strip().lower()

        if proto_part not in ("tcp", "udp"):
            raise ValueError(f"Invalid protocol '{proto_part}' in {item}; must be 'tcp' or 'udp'")

        if not port_part:
            raise ValueError(f"Missing port number in: {item}")

        if "-" in port_part:
            range_parts = port_part.split("-")
            if len(range_parts) != 2:
                raise ValueError(f"Invalid port range format: {port_part}")
            p_start_s, p_end_s = range_parts[0].strip(), range_parts[1].strip()
            if not (p_start_s.isdigit() and p_end_s.isdigit()):
                raise ValueError(f"Non-numeric port in range: {port_part}")
            p_start, p_end = int(p_start_s), int(p_end_s)
        else:
            if not port_part.isdigit():
                raise ValueError(f"Non-numeric port: {port_part}")
            p_start = int(port_part)
            p_end = p_start

        if not (1 <= p_start <= 65535):
            raise ValueError(f"Port {p_start} out of range 1-65535")
        if not (1 <= p_end <= 65535):
            raise ValueError(f"Port {p_end} out of range 1-65535")
        if p_start > p_end:
            raise ValueError(f"Port range start {p_start} > end {p_end}")

        parsed.append((p_start, p_end, proto_part))

    return parsed


def auto_proxied(ports) -> bool:
    """
    Returns True only if every port is in {80, 443, 8080, 8443} and every protocol is tcp.
    """
    if isinstance(ports, str):
        try:
            ports = parse_ports(ports)
        except ValueError:
            return False
    elif not isinstance(ports, (list, tuple)):
        return False

    if not ports:
        return False

    for item in ports:
        if isinstance(item, str):
            try:
                sub_parsed = parse_ports(item)
            except ValueError:
                return False
            for p_start, p_end, proto in sub_parsed:
                if proto != "tcp":
                    return False
                if p_start != p_end or p_start not in ALLOWED_PROXIED_PORTS:
                    return False
        elif isinstance(item, (tuple, list)) and len(item) >= 3:
            p_start, p_end, proto = item[0], item[1], item[2]
            if proto != "tcp":
                return False
            if p_start != p_end or p_start not in ALLOWED_PROXIED_PORTS:
                return False
        else:
            return False

    return True


def plan_id_and_hash(plan_dict: dict) -> tuple[str, str]:
    """
    Computes plan_id and sha256hex:
    - plan_id is YYYYMMDD-HHMMSS-<first 6 of hash> in UTC
    - hash is sha256 of canonical JSON (sorted keys) of plan body without id/hash fields.
    """
    excluded = {"plan_id", "id", "hash", "sha256"}
    body = {k: v for k, v in plan_dict.items() if k not in excluded}

    canonical_str = json.dumps(body, sort_keys=True, separators=(',', ':'))
    sha256hex = hashlib.sha256(canonical_str.encode('utf-8')).hexdigest()

    timestamp_str = None
    if "created_utc" in body and isinstance(body["created_utc"], str):
        try:
            dt_str = body["created_utc"].replace("Z", "+00:00")
            dt = datetime.fromisoformat(dt_str).astimezone(timezone.utc)
            timestamp_str = dt.strftime("%Y%m%d-%H%M%S")
        except Exception:
            pass

    if not timestamp_str and "plan_id" in plan_dict and isinstance(plan_dict["plan_id"], str):
        parts = plan_dict["plan_id"].split("-")
        if len(parts) >= 2 and len(parts[0]) == 8 and len(parts[1]) == 6:
            timestamp_str = f"{parts[0]}-{parts[1]}"

    if not timestamp_str:
        timestamp_str = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")

    plan_id = f"{timestamp_str}-{sha256hex[:6]}"
    return plan_id, sha256hex


def _normalize_rule(rule) -> tuple[str, str, int | None, int | None]:
    """
    Extracts (protocol_num, source, port_min, port_max) from an OCI rule, dict, or tuple.
    """
    if isinstance(rule, (tuple, list)):
        p_min, p_max = rule[0], rule[1]
        proto = str(rule[2]).lower()
        proto_num = "6" if proto in ("6", "tcp") else ("17" if proto in ("17", "udp") else proto)
        src = rule[3] if len(rule) > 3 else "0.0.0.0/0"
        return proto_num, src, p_min, p_max

    def get_attr(obj, key):
        if isinstance(obj, dict):
            return obj.get(key)
        return getattr(obj, key, None)

    proto_raw = get_attr(rule, "protocol")
    if proto_raw is not None:
        p_str = str(proto_raw).lower()
        if p_str in ("6", "tcp"):
            proto_num = "6"
        elif p_str in ("17", "udp"):
            proto_num = "17"
        else:
            proto_num = p_str
    else:
        proto_num = None

    source = get_attr(rule, "source")

    tcp_opts = get_attr(rule, "tcp_options")
    udp_opts = get_attr(rule, "udp_options")
    opts = tcp_opts if proto_num == "6" else udp_opts

    p_min, p_max = None, None
    if opts is not None:
        dest_range = get_attr(opts, "destination_port_range")
        if dest_range is not None:
            p_min = get_attr(dest_range, "min")
            p_max = get_attr(dest_range, "max")

    return proto_num, source, p_min, p_max


def diff_ingress(existing_rules, wanted) -> list:
    """
    Returns list of wanted rules not already present.
    Matches on protocol number (6=tcp/17=udp), source 0.0.0.0/0, destination port range.
    """
    if not wanted:
        return []

    existing_sigs = set()
    for r in existing_rules or []:
        sig = _normalize_rule(r)
        existing_sigs.add(sig)

    missing = []
    for w in wanted:
        sig = _normalize_rule(w)
        if sig not in existing_sigs:
            missing.append(w)

    return missing


def diff_dns(existing_records, name: str, zone: str) -> bool:
    """
    Returns True (needs_create) unless an A record <name>.<zone> -> PUBLIC_IP already exists.
    """
    target_name = f"{name}.{zone}".lower().rstrip(".")

    for r in existing_records or []:
        if isinstance(r, dict):
            rtype = r.get("type")
            rname = r.get("name")
            rcontent = r.get("content")
        else:
            rtype = getattr(r, "type", None)
            rname = getattr(r, "name", None)
            rcontent = getattr(r, "content", None)

        if rtype and str(rtype).upper() == "A":
            if rname and str(rname).lower().rstrip(".") == target_name:
                if rcontent and str(rcontent).strip() == PUBLIC_IP:
                    return False

    return True


# ==============================================================================
# Helpers
# ==============================================================================

def format_rule_human(rule, service_name: str) -> str:
    proto_num, src, p_min, p_max = _normalize_rule(rule)
    proto_name = "TCP" if proto_num == "6" else ("UDP" if proto_num == "17" else proto_num)
    port_str = f"{p_min}-{p_max}" if p_min != p_max else f"{p_min}"
    source_str = src if src else "0.0.0.0/0"
    return f"{proto_name} {port_str} from {source_str} (add-service {service_name})"


def build_wanted_ingress_rules(service_name: str, parsed_ports: list[tuple[int, int, str]]) -> list:
    rules = []
    for p_min, p_max, proto in parsed_ports:
        port_range = oci.core.models.PortRange(min=p_min, max=p_max)
        if proto == "tcp":
            tcp_options = oci.core.models.TcpOptions(destination_port_range=port_range)
            udp_options = None
            proto_num = "6"
        else:
            tcp_options = None
            udp_options = oci.core.models.UdpOptions(destination_port_range=port_range)
            proto_num = "17"

        rule = oci.core.models.IngressSecurityRule(
            protocol=proto_num,
            source="0.0.0.0/0",
            is_stateless=False,
            description=f"add-service {service_name}",
            tcp_options=tcp_options,
            udp_options=udp_options
        )
        rules.append(rule)
    return rules


def get_cf_token() -> str:
    """
    Reads Cloudflare token securely from CF_TOKEN_PATH.
    Exits with code 3 if missing. Never logs or prints token.
    """
    if not os.path.isfile(CF_TOKEN_PATH):
        sys.stderr.write(f"ERROR: script token not installed at {CF_TOKEN_PATH}\n")
        sys.exit(3)
    try:
        with open(CF_TOKEN_PATH, "r", encoding="utf-8") as f:
            token = f.read().strip()
        if not token:
            sys.stderr.write(f"ERROR: script token not installed at {CF_TOKEN_PATH}\n")
            sys.exit(3)
        return token
    except Exception:
        sys.stderr.write(f"ERROR: script token not installed at {CF_TOKEN_PATH}\n")
        sys.exit(3)


def cf_api_request(method: str, path: str, token: str, payload: dict | None = None) -> dict:
    url = f"{CF_API_BASE}{path}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            resp_body = resp.read().decode("utf-8")
            return json.loads(resp_body)
    except urllib.error.HTTPError as e:
        error_body = ""
        try:
            error_body = e.read().decode("utf-8")
        except Exception:
            pass
        raise RuntimeError(f"Cloudflare API HTTP {e.code}: {error_body}")
    except Exception as e:
        raise RuntimeError(f"Cloudflare API request failed: {e}")


def get_cf_dns_records(zone_id: str, token: str) -> list[dict]:
    records = []
    page = 1
    while True:
        path = f"/zones/{zone_id}/dns_records?per_page=100&page={page}"
        data = cf_api_request("GET", path, token)
        if not data.get("success"):
            err_msg = json.dumps(data.get("errors", []))
            raise RuntimeError(f"Cloudflare DNS query failed for zone {zone_id}: {err_msg}")
        result = data.get("result", [])
        records.extend(result)

        result_info = data.get("result_info", {})
        total_pages = result_info.get("total_pages", 1)
        if page >= total_pages or not result:
            break
        page += 1
    return records


def create_cf_dns_record(zone_id: str, token: str, name: str, zone: str, proxied: bool) -> dict:
    path = f"/zones/{zone_id}/dns_records"
    payload = {
        "type": "A",
        "name": f"{name}.{zone}",
        "content": PUBLIC_IP,
        "proxied": proxied,
        "ttl": 1
    }
    data = cf_api_request("POST", path, token, payload)
    if not data.get("success"):
        err_msg = json.dumps(data.get("errors", []))
        raise RuntimeError(f"Failed to create Cloudflare DNS record in zone {zone_id}: {err_msg}")
    return data


def get_oci_vnc_client():
    signer = oci.auth.signers.InstancePrincipalsSecurityTokenSigner()
    return oci.core.VirtualNetworkClient(config={"region": REGION}, signer=signer)


# ==============================================================================
# Plan & Apply Logic
# ==============================================================================

def run_plan(name: str, ports_str: str, proxied_mode: str, oci_only: bool):
    validate_name(name)
    parsed_ports = parse_ports(ports_str)

    normalized_ports = [
        f"{p_start}-{p_end}/{proto}" if p_start != p_end else f"{p_start}/{proto}"
        for p_start, p_end, proto in parsed_ports
    ]

    if proxied_mode == "auto":
        proxied = auto_proxied(parsed_ports)
    elif proxied_mode == "yes":
        proxied = True
    elif proxied_mode == "no":
        proxied = False
    else:
        raise ValueError(f"Invalid proxied mode: {proxied_mode}")

    # OCI live read
    vnc = get_oci_vnc_client()
    sec_list = vnc.get_security_list(SECLIST_ID).data
    existing_ingress = sec_list.ingress_security_rules
    wanted_rules = build_wanted_ingress_rules(name, parsed_ports)
    new_rules = diff_ingress(existing_ingress, wanted_rules)
    oci_add_strings = [format_rule_human(r, name) for r in new_rules]

    # Cloudflare live read
    dns_add = {}
    if not oci_only:
        cf_token = get_cf_token()
        for zone, zone_id in ZONES.items():
            records = get_cf_dns_records(zone_id, cf_token)
            dns_add[zone] = diff_dns(records, name, zone)

    now_utc_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    plan_dict = {
        "name": name,
        "ports": normalized_ports,
        "proxied": proxied,
        "oci_add": oci_add_strings,
        "dns_add": dns_add,
        "created_utc": now_utc_iso,
        "version": 1
    }
    if oci_only:
        plan_dict["oci_only"] = True

    plan_id, sha256hex = plan_id_and_hash(plan_dict)

    os.makedirs(PLANS_DIR, exist_ok=True)
    plan_path = os.path.join(PLANS_DIR, f"{plan_id}.json")

    plan_to_write = dict(plan_dict)
    plan_to_write["plan_id"] = plan_id
    plan_to_write["hash"] = sha256hex

    with open(plan_path, "w", encoding="utf-8") as f:
        json.dump(plan_to_write, f, indent=2)
    os.chmod(plan_path, 0o600)

    print(f"Plan ID:   {plan_id}")
    print(f"Plan Hash: {sha256hex}")
    print()
    print("OCI Ingress Additions:")
    if oci_add_strings:
        for r_str in oci_add_strings:
            print(f"  + {r_str}")
    else:
        print("  (none - already present)")

    print()
    print("Cloudflare DNS Additions:")
    if oci_only:
        print("  (skipped - oci-only mode)")
    else:
        for zone, needed in dns_add.items():
            if needed:
                print(f"  + A {name}.{zone} -> {PUBLIC_IP} (proxied={proxied}, ttl=1)")
            else:
                print(f"  (none - {name}.{zone} already present)")

    return plan_id, sha256hex


def run_apply(plan_id: str):
    plan_file = os.path.join(PLANS_DIR, f"{plan_id}.json")
    if not os.path.isfile(plan_file):
        sys.stderr.write(f"ERROR: plan file not found at {plan_file}\n")
        sys.exit(4)

    with open(plan_file, "r", encoding="utf-8") as f:
        plan_dict = json.load(f)

    _, recomputed_hash = plan_id_and_hash(plan_dict)

    token_file = os.path.join(APPROVALS_DIR, f"{plan_id}.token")
    if not os.path.isfile(token_file):
        sys.stderr.write("ERROR: approval missing or hash mismatch\n")
        sys.exit(4)

    with open(token_file, "r", encoding="utf-8") as f:
        approval_hash = f.read().strip()

    if approval_hash != recomputed_hash:
        sys.stderr.write("ERROR: approval missing or hash mismatch\n")
        sys.exit(4)

    if plan_dict.get("oci_only") is True:
        sys.stderr.write("ERROR: oci-only plans cannot be applied (test artifacts)\n")
        sys.exit(5)

    name = plan_dict["name"]
    parsed_ports = parse_ports(plan_dict["ports"])
    proxied = plan_dict["proxied"]

    # Re-read live state
    cf_token = get_cf_token()
    vnc = get_oci_vnc_client()
    sec_list = vnc.get_security_list(SECLIST_ID).data
    existing_ingress = sec_list.ingress_security_rules
    wanted_rules = build_wanted_ingress_rules(name, parsed_ports)
    new_rules = diff_ingress(existing_ingress, wanted_rules)
    current_oci_add = [format_rule_human(r, name) for r in new_rules]

    current_dns_add = {}
    for zone, zone_id in ZONES.items():
        records = get_cf_dns_records(zone_id, cf_token)
        current_dns_add[zone] = diff_dns(records, name, zone)

    is_empty = (len(current_oci_add) == 0 and not any(current_dns_add.values()))
    is_same_as_plan = (
        sorted(current_oci_add) == sorted(plan_dict.get("oci_add", [])) and
        current_dns_add == plan_dict.get("dns_add", {})
    )

    if not is_empty and not is_same_as_plan:
        sys.stderr.write("ERROR: live state drifted from plan; re-plan\n")
        sys.exit(6)

    actions_log = []

    # Execute changes if not empty
    if not is_empty:
        if new_rules:
            full_ingress = list(existing_ingress) + new_rules
            update_details = oci.core.models.UpdateSecurityListDetails(
                ingress_security_rules=full_ingress,
                egress_security_rules=sec_list.egress_security_rules
            )
            vnc.update_security_list(SECLIST_ID, update_details)
            actions_log.append({
                "action": "oci_update_security_list",
                "rules_added": current_oci_add,
                "status": "success"
            })

        for zone, needed in current_dns_add.items():
            if needed:
                zone_id = ZONES[zone]
                create_cf_dns_record(zone_id, cf_token, name, zone, proxied)
                actions_log.append({
                    "action": "cf_create_dns_record",
                    "zone": zone,
                    "record": f"A {name}.{zone} -> {PUBLIC_IP}",
                    "proxied": proxied,
                    "status": "success"
                })

    # Read back verification
    sec_list_after = vnc.get_security_list(SECLIST_ID).data
    remaining_missing = diff_ingress(sec_list_after.ingress_security_rules, wanted_rules)
    readback_mismatch = bool(remaining_missing)

    dns_readback_status = {}
    for zone, zone_id in ZONES.items():
        records_after = get_cf_dns_records(zone_id, cf_token)
        still_needs_create = diff_dns(records_after, name, zone)
        if still_needs_create:
            readback_mismatch = True
            dns_readback_status[zone] = "missing"
        else:
            # Check proxied flag matches plan
            fqdn = f"{name}.{zone}".lower().rstrip(".")
            matching = [
                r for r in records_after
                if str(r.get("type", "")).upper() == "A"
                and str(r.get("name", "")).lower().rstrip(".") == fqdn
                and str(r.get("content", "")).strip() == PUBLIC_IP
            ]
            if not matching or matching[0].get("proxied") != proxied:
                readback_mismatch = True
                dns_readback_status[zone] = "proxy_mismatch"
            else:
                dns_readback_status[zone] = "verified"

    read_back_outcome = {
        "oci_missing": [format_rule_human(r, name) for r in remaining_missing],
        "dns": dns_readback_status,
        "matched": not readback_mismatch
    }

    # Write log segment
    now_dt = datetime.now(timezone.utc)
    utc_iso = now_dt.strftime("%Y-%m-%dT%H%M%SZ")
    log_filename = f"{utc_iso}_{plan_id}_add-service.log"
    os.makedirs(LOG_DIR, exist_ok=True)
    log_path = os.path.join(LOG_DIR, log_filename)

    log_content = {
        "plan_id": plan_id,
        "approval_hash": approval_hash,
        "plan": plan_dict,
        "actions": actions_log,
        "read_back": read_back_outcome,
        "result": "no-op" if is_empty else ("success" if not readback_mismatch else "mismatch"),
        "timestamp_utc": now_dt.isoformat()
    }

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log_content, f, indent=2)

    os.chown(log_path, 0, 0)
    os.chmod(log_path, 0o444)

    # Dropbox backup via rclone
    yyyy = now_dt.strftime("%Y")
    mm = now_dt.strftime("%m")
    dropbox_dest = f"dropbox:cloud-ops/logs/{yyyy}/{mm}/"
    backup_cmd = [
        "sudo", "-n", "-u", "aylons",
        "env", "HOME=/home/aylons",
        "rclone", "copy", log_path, dropbox_dest
    ]
    try:
        res = subprocess.run(backup_cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"BACKUP FAILED: rclone failed with code {res.returncode}: {res.stderr.strip()}")
            sys.exit(8)
    except Exception as e:
        print(f"BACKUP FAILED: {e}")
        sys.exit(8)

    if readback_mismatch:
        sys.stderr.write("ERROR: read-back verification failed: live state does not match plan\n")
        sys.exit(7)

    print(f"APPLIED {plan_id}")
    sys.exit(0)


def main():
    if os.geteuid() != 0:
        sys.stderr.write("ERROR: this script must be run as root (or via sudo)\n")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="cloud-ops add-service procedure")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--plan", action="store_true", help="Generate a plan")
    group.add_argument("--apply", metavar="PLAN_ID", help="Apply an approved plan by PLAN_ID")

    parser.add_argument("--name", help="Service name (single DNS label, a-z0-9-)")
    parser.add_argument("--ports", help="Ports spec, e.g. 8080/tcp,3478/udp,50100-50300/udp")
    parser.add_argument("--proxied", choices=["auto", "yes", "no"], default="auto", type=str.lower, help="Cloudflare proxy mode")
    parser.add_argument("--oci-only", action="store_true", dest="oci_only", help="OCI security list only, skip Cloudflare")

    args = parser.parse_args()

    if args.plan:
        if not args.name or not args.ports:
            parser.error("--name and --ports are required when --plan is specified")
        run_plan(args.name, args.ports, args.proxied, args.oci_only)
    elif args.apply:
        run_apply(args.apply)


if __name__ == "__main__":
    main()
