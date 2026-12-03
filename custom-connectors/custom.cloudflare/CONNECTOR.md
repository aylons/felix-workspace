# Cloudflare

- `custom.cloudflare` connects Muse to Cloudflare through its REST API. It authenticates with the registered `api_key` credential and calls only `api.cloudflare.com`.

- Helpers live in `~/workspace/custom-connectors/custom.cloudflare/bin/`. `cf.py` runs read-only operations for token verification, zone listing, DNS listing and zone settings.

- Use this connector for reading and verification only. Gustavo decided on 2026-11-17 that the tokens in the cloud-ops scripts on bruno-home are the ones that write, while this connector token has read access.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect.

```json
{
  "provider": "cloudflare",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["api.cloudflare.com"]
}
```

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py verify
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Verify the token

- Verify the stored token against the account endpoint and read its status. This operation reads data and was verified live on 2026-11-17 with HTTP 200 and an active status.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py verify-account --account-id a64e964f2b45fbdace5d31770a076f52
```

- Do not use the `verify` command for this token. It calls the user token endpoint, which returns HTTP 401 for an account-owned token even when the token is valid.

- The first token value stored on 2026-11-17 failed with HTTP 400 and Cloudflare error 6003/6111, which means the Authorization header format was invalid. Gustavo re-pasted the value and the replacement works.

## List zones

- List every zone the token can read. This operation reads data and follows pagination with 100 results per page.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py zones
```

- Read each zone name and ID from the result. Keep the zone ID for DNS and settings calls. Verified live on 2026-11-17, when it returned aylons.com and aylons.com.br in the account a64e964f2b45fbdace5d31770a076f52.

## List DNS records for a zone

- List every DNS record in one zone. This operation reads data and follows pagination with 100 results per page.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py dns --zone-id <zone-id>
```

- Read each record type, name, content, proxied flag and TTL from the result. Verified live on 2026-11-17, when it returned 22 records for aylons.com and 18 records for aylons.com.br.

## Read zone settings

- Read one zone, its SSL setting, or all of its settings. These operations read data.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py zone --zone-id <zone-id>
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py ssl --zone-id <zone-id>
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py settings --zone-id <zone-id>
```

- Read the SSL mode from the ssl result value. Verified live on 2026-11-17, when both zones reported SSL mode Full.

## Recover from errors

- HTTP 400 with error 6003 and error chain 6111 means Cloudflare rejected the Authorization header format. Replace the stored credential with the token secret copied from the token creation success screen, because the token ID shown in the token list is not the secret.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- This connector has no write operation. Do not use it to change DNS, SSL or any other setting.

- The stored token is an account-owned token with read permissions only. Its verified inventory from 2026-11-17 is saved at `~/workspace/cloud-ops/inventory/cloudflare-inventory-2026-11-17.org`.

## Related skills

- No related skill exists yet. The planned cloud-ops skill will live with the cloud-ops project on bruno-home once Gustavo approves the repo build.
