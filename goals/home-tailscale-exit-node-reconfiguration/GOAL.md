# Home Tailscale exit-node reconfiguration

Goal ID: goal_55a96b03b9ab
Goal slug: home-tailscale-exit-node-reconfiguration

## Description
Reconfigure the home Tailscale routing so Home Assistant is no longer an exit node. Devices capable of running Tailscale get their own client, incapable devices are served by kecho as NAT, and kecho is the sole exit node.
