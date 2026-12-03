# Butanta parallel network paths via dock Ethernet

Goal ID: goal_f3b2523aa87d
Goal slug: butanta-parallel-network-paths-via-dock-ethernet

## Description
Once Gustavo finishes the office↔pantry cabling, Felix sets up the parallel network paths for butanta using the Wavlink dock's Ethernet (cdc_ncm, passed through to VM 202): options include a LAN-fabric path independent of the Proxmox bridge via the office/pantry runs, and a modem-side (192.168.0.0/24) path at the pantry. Loop safety is a hard constraint: never bridge the dock NIC to ens18, no IP forwarding, deliberate routes only (no default route on a LAN-side leg). Groundwork already done 2026-11-24: NetworkManager profile "Dock Ethernet manual" with autoconnect off, ip_forward verified 0.
