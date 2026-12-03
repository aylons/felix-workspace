# Label Printer Report - Outline

## Purpose
Answer one practical question: is the 58 mm class the more fun choice, and which version is worth buying under a $40 target for family labels and a future Home Assistant -> ESP32 -> printer path?

## 1. Verdict
- Claim: yes, the continuous-roll 53-58 mm pocket-printer class is the most playful format because it prints variable-length notes, doodles and image-based labels; a compact die-cut label maker is better for durable inventory labels.
- Sources: Phomemo T02 official specs; PeriPage A6 supplier specs; Phomemo M110 official specs.

## 2. What 58 mm actually means
- Claim: "58 mm" usually describes media/roll width, not the printable image width. Common 203 dpi mechanisms are 384 dots, about 48 mm printable.
- Source: MozgAI/sticker-mac protocol and FAQ.

## 3. Price and feature snapshot
- Claim: under $40, the credible options are an unbranded 58 mm receipt/ESC-POS printer, a cat/pocket printer, PeriPage A6/A6 2nd, or selected T02 variants; new M110/M220/B21 units usually exceed the cap.
- Sources: Temu search result; TVCMALL/BarcoderScanner PeriPage listings; Phomemo official product pages; Grabtech Niimbot listing.

## 4. Candidate cards
- White-label 58 mm receipt/ESC-POS: cheapest and easiest ESP32 route, but continuous thermal paper and seller ambiguity.
- PeriPage A6/A6 2nd: the fun choice with 58 mm paper and sticker-roll support; verify exact DPI/variant and app before checkout.
- Phomemo T02: polished pocket-sticker experience, 53 mm paper, 48 mm effective width; official variant pricing touches the cap.
- Phomemo M110: better label-maker mechanics and die-cut media, but 20-50 mm labels and over target new.
- M220 and Niimbot B21: capable but poor fit for this specific budget.

## 5. Family use
- Claim: continuous rolls win for pantry strips, gift tags, notes and Leo's temporary name/art labels; colored or patterned thermal stock changes the paper, not the black-only print head.
- Sources: official Phomemo app/media descriptions and label-paper listings.

## 6. Automation path
- Claim: the architecture is already de-risked by public implementations; QR codes can be rasterized and printed like any bitmap. White-label ESC/POS/BLE or known cat-printer protocols are lowest friction; Phomemo/Niimbot also have reverse-engineered paths.
- Sources: ahmetozer/Thermal-Cat-Printer-ESP32-Mqtt-ESCPOS; rnrobles/esc-thermal-printer-ble; MozgAI/sticker-mac; rbaron/catprinter.

## 7. Buy gate
- Recommendation: prefer an exact model with a public protocol match and delivered total <= $25; accept <= $35 if it includes useful self-adhesive rolls. Test with the stock app first, then capture BLE identity and print a 384 px monochrome bitmap from the ESP32 path.
- Caveat: prices are search snapshots observed 2026-10-14, not checkout quotes. Shipping, taxes, bundles and variant bait can change the total.

## 8. Sources and caveats
- Include direct source URLs and brief evidence notes.
- State the limitation that Niimbot US direct pricing did not surface and marketplace prices were not verified at checkout.
