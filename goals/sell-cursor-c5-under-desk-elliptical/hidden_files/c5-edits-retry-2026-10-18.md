# C5 listing edits retry — run log (2026-10-18 ~08:24 CDT, cron c5-listing-edits-retry)

## Result: 4 of 5 done; OfferUp BLOCKED

- Nextdoor (https://nextdoor.com/for_sale_and_free/def42271-1f6e-4faf-83fd-1ba8701f8824/): $50 → $35 verified live; "12 speed levels (per the manufacturer's spec)" added. In-place edit, saved fine. Note: description reads "Received as a Christmas gift, lightly used" — no "unused (new, open box)" wording existed there; nothing removed.
- Mercari (https://www.mercari.com/us/item/m36237462933/): $59.55 → $41.69 verified live (shows 30% OFF badge); 12-speeds claim added to description; photos untouched; no messages sent.
- Facebook Marketplace (https://www.facebook.com/marketplace/item/3981637351972709): $50 → $35 verified live (price-drop display with $50 struck through); 12-speeds claim added; "Listing updated" toast; in place, no delete/repost.
- Craigslist post 7974112467: $50 → $35 verified live (title now ends "- $35"); 12-speeds claim added; listing shows updated 08:27 CDT.
- OfferUp: FAILED (one attempt, per no-hammer rule). Listing found via public search: https://offerup.com/item/detail/3f3cbdfc-41be-34a6-b165-9c0d4478611c — "CURSOR C5 Under-Desk Electric Elliptical — Like New", $50. /selling (My items) dashboard persistently errored ("Sorry, something went wrong", ~8 retries); listing detail page rendered a logged-out header not recognizing the valid signed-in Gustavo session, so no owner Edit controls appeared. No changes made; nothing deleted/reposted; no one messaged. OfferUp still shows $50. Suggested next: retry when OfferUp's dashboard loads, or Gustavo edits it himself in the app (~2 min: price $50→$35, add "12 speed levels (per the manufacturer's spec)" line).

## Facts observed worth recording
- The actual listing description text on the live sites is: "CURSOR Fitness C5 under-desk electric elliptical. Received as a Christmas gift, lightly used. Forward and reverse, manual + auto modes. ... LCD tracks time, speed, distance, count, and calories. Ultra-quiet. Includes remote control, power cord, and manual." The "unused (new, open box)" wording from the Oct 13 audit does NOT appear in the live descriptions (they say "lightly used") — so it wasn't preserved/removed on Nextdoor/Craigslist; the exact wording source was never on file.
- Mercari: the $59.55→$41.69 edit held live.
- OfferUp listing URL on file now: https://offerup.com/item/detail/3f3cbdfc-41be-34a6-b165-9c0d4478611c
- eBay C5 draft untouched per scope.
