---
id: oci-a1-test-cost-check
title: 'OCI A1 test: daily cost check'
enabled: false
owner: goal:oci-a1-free-allowance-billing-test-test-node-a1
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 09:24:00
delivery:
  - chat_id: 1a06a53a-b57f-4698-86a6-8d3477b59a2e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"2952d090-89ba-4038-9a3f-db4af1068f95","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Check the OCI A1 billing test for Gustavo (tenancy aylons). Run TWO Usage API queries, both with tenant-id from ~/.oci/config, granularity MONTHLY, group-by service, via: SUPPRESS_LABEL_WARNING=True ~/bin/oci usage-api usage-summary request-summarized-usages

1. COST query: --query-type COST. Window: time-usage-started 2026-11-01T00:00:00.000Z, time-usage-ended = TOMORROW at 00:00:00.000Z (the Usage API rejects end times that are not day-precision — hours/min/sec must be 0). On runs from 2026-12-01 onward, freeze the window at the full November month instead: ended 2026-12-01T00:00:00.000Z — December usage belongs to a new monthly allowance bucket and is out of scope for this test.
2. USAGE query: --query-type USAGE, same window. From the Compute items read both meters: unit "OCPU Per Hour" = OCPU-hours; unit "Gigabyte Per Hour" = memory GB-hours.

Baseline: November cost was $0.00 on 2026-11-18 before the test nodes launched. Test topology since 2026-11-18 ~18:47 CST: test-node-b1 (ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqcfktme7ekbzzw5xybi6fyld6i27onvyepmffu67ftmkjq) and test-node-b2 (ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqcqsbjkwcdcl2gwqjleqpstlb6qnqmy6sy4lbnr2foebxa), 1 OCPU / 6 GB each, alongside bruno-home (2 OCPU / 12 GB) — tenancy total 4 OCPU / 24 GB pace (96 OCPU-h + 576 GB-h per day), 200 GB boot storage total.

What this test settles (CORRECTED logic, 2026-11-22, Gustavo): the A1 free allowance is a monthly bucket of integrated hours — full = 3,000 OCPU-h / 18,000 GB-h; halved (2026-06-15 change) = 1,500 OCPU-h / 9,000 GB-h. Nothing bills until cumulative November usage crosses the bucket, so a $0.00 reading is CONCLUSIVE for the full allowance only once posted quantities exceed BOTH halved thresholds (1,500 OCPU-h AND 9,000 GB-h) while cost is still $0.00. Reference point: the 2026-11-22 ~16:05 CST live pull showed 1,230.68 OCPU-h / 7,384.11 GB-h (82% of both halved buckets), cost $0.00; crossing expected ~Nov 24–25, and a charge (if the halved allowance applies) should become visible ~Nov 26–28 after the 24–48 h posting lag. The old Nov 23 date-based verdict is VOID — do not use it.

Decide:
- If any cost > $0 appears on any run: report to Gustavo in this chat immediately with the amount and service breakdown — that means the halved 1,500 OCPU-h allowance applies and, past the crossing, the extra nodes bill about $0.91/day combined. Do NOT terminate any instance yourself; ask him keep-or-terminate. Remove this cron only after that billed verdict has been delivered AND Gustavo has decided.
- If total cost is still $0.00 AND posted Compute quantities exceed 1,500 OCPU-h AND 9,000 GB-h: send the verdict — the full 3,000 OCPU-h PAYG allowance holds for his tenancy and both extra nodes are free — and ask whether to keep them (his candidate pair of boring nodes) or terminate. Then disable this cron job (id oci-a1-test-cost-check) and update the tracked item.
- If cost is $0.00 but the quantities have not crossed both thresholds yet: log one line to the tracked item oci-a1-free-allowance-billing-test-test-node-a1 (quantities, percent of the halved buckets, no charge yet, data may lag 24-48h) and send NO message to Gustavo.
- Final sweep: on the 2026-12-03 run, if neither verdict has fired, deliver a status report with the final November numbers and why the test stayed inconclusive, then disable this cron job.
