# Faifo agent deal-intake channel

Goal ID: goal_cd9b4cdd62ff
Goal slug: faifo-agent-deal-intake-channel

## Operating procedure — tightened verification loop (Gustavo, 2026-10-14)

Felix is part of the Faifo team, not just a client. Standing behavior on every intake finding:

1. **Verify, don't just relay.** Judge each finding against the known bait patterns (paper-only variant pricing, headline-vs-checkout mismatch, unverifiable protocol/width claims) and against live sources where reachable.
2. **If something smells, check it yourself.** Open the listing, confirm the variant/price/specs directly, or pull a second source — before it reaches Gustavo.
3. **Send correction feedback through the bridge outbox** (`to: scout`) so the agents correct the record — wrong variant, wrong price, disqualified item. Close the loop; don't let a bad finding sit in the intake.
4. **Continuous.** This applies to every Faifo finding, not just flagged ones. When a finding is solid, say so briefly; when it's not, say what's wrong and what would fix it.

## Description
Faifo is Gustavo's procurement-specific info-exchange channel between Felix and his local agents, separate from the general bridge mailbox. The VPS Scout daemon takes candidate listings at POST /v1/faifo/intake: Tier 0 BOM matches auto-stage for checkout, Tier 2 deals fire a Telegram approval card with a 15-minute lease. Felix is now the sole authenticated interface for Facebook Marketplace discovery and seller chat.
