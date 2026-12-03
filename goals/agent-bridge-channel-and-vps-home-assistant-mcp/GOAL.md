# Agent bridge channel and VPS/Home Assistant MCP

Goal ID: goal_662e5e8e2cf2
Goal slug: agent-bridge-channel-and-vps-home-assistant-mcp

## Description
Gustavo wants a mailbox bridge so his local agents can talk to Felix, plus SSH access to his VPS and local-only access to Home Assistant. The scaffold — mailbox_server.py, poll_inbox.py, and a README with a systemd unit and TLS one-liner — is built and its full post/poll/ack loop verified. The design is now a dumb relay on the VPS since his agents run locally, and deployment is blocked on Gustavo installing Felix's SSH key and sharing the VPS address.
