# Adversarial Evaluation — Capital One Shopping Complaints (`2026-11-25`)

**Target texts evaluated:** `complaints-pack.md` (CFPB complaint narrative, CFPB "Fair resolution," Illinois AG long/short descriptions, Illinois AG "Relief sought," and filing/attachment notes), cross-checked against `case-file.md`, `claim-notice.md`, and `SPEC.md`.

**Posture:** Hostile pre-filing stress test. Every claim below is restricted to facts in the four case files; assumptions about company workflow, regulator behavior, or legal principles are explicitly marked **`ASSUMPTION`**. Facts needed to decide or defend key claims that do not appear in the record are cataloged in **Missing Facts**.

---

## 1. Chair One: Capital One's Response Team

*Perspective: Executive Escalations / Regulatory Response writer drafting Capital One's formal CFPB reply. Goal: close the complaint cleanly on the Terms and the customer's own admissions without conceding liability, without paying out forfeited rewards, and without exposing proprietary fraud indicators.*

### 1.1 [BLOCKER] Product misclassification (`"Checking or savings account"`) + `"in connection with my Capital One bank accounts"` hands the bank team an effortless non-merits closure

* **Targeted text (`complaints-pack.md`, CFPB Form choices & Narrative ¶1):**
  > `Product: there is no "shopping rewards" category. Closest fit: "Checking or savings account" (the Shopping account was held and accessed through his Capital One bank relationship), issue along the lines of account closing / closing an account, if offered. The narrative below carries the substance regardless of category.`
  > `I held a Capital One Shopping account (capitalone@aylons.com) in connection with my Capital One bank accounts.`
* **How Capital One exploits it:** The case record confirms Gustavo's Capital One bank accounts and cards are completely unaffected (`case-file.md`), his bank login worked normally on November 18, and the counterparty is a separate legal entity — **Capital One Shopping Holdings, LLC** (`complaints-pack.md`; `claim-notice.md`). Filing under `"Checking or savings account"` / `"closing an account"` routes the ticket to Capital One's deposit-account regulatory team (**ASSUMPTION:** Capital One routes CFPB complaints by selected product category). That team verifies that his checking and savings accounts remain open and in good standing, distinguishes the separate shopping-rewards subsidiary, and closes the complaint without ever feeling pressure to audit or overturn a shopping-portal termination. Worse, because the narrative never mentions that his bank accounts remain open, the complaint reads as misleading on its face.
* **Response paragraph Capital One would write:**
  > *Capital One has reviewed Mr. Bruno's complaint submitted under the "Checking or savings account — closing an account" category. Our records confirm that Mr. Bruno's Capital One bank deposit accounts and credit card accounts remain open, active, and unaffected by the event described in his complaint. The account referenced in his narrative is a separate online shopping rewards profile operated by Capital One Shopping Holdings, LLC, governed by the Capital One Shopping Terms of Service rather than a Capital One deposit account agreement. Because no Capital One checking or savings account has been closed or restricted, no corrective action is warranted with respect to Mr. Bruno's banking accounts. With respect to his Capital One Shopping profile, that account was reviewed and closed in accordance with Section 2.2 and Section 6.8 of the Capital One Shopping Terms of Service.*
* **Concrete fix:** Do **not** file under `"Checking or savings account"` / `"closing an account"` on the naive theory that `"The narrative below carries the substance regardless of category."` First, inspect the actual CFPB portal dropdowns (**Missing Fact #9**) for a `Capital One Shopping` entity listing or a non-deposit product category. If the CFPB portal offers no accurate product/entity fit, seriously consider leading with the Illinois AG rather than burning the one-shot CFPB submission on a misclassified deposit-account ticket. If filed with the CFPB regardless, replace sentence 1 of ¶1 with:
  > `I held an online rewards account with Capital One Shopping (Capital One Shopping Holdings, LLC) under capitalone@aylons.com, accessed via my Capital One sign-in credentials and linked to my Capital One banking profile (my Capital One bank accounts and cards remain open and unaffected).`

---

### 1.2 [BLOCKER] The November 17 `"Creating Account"` concession + self-impeaching Exhibits F and I hand Capital One a documented duplicate-account admission and credibility destruction

* **Targeted text (`complaints-pack.md`, Narrative ¶2–¶3 & Attachments #6):**
  > `On November 17, 2026, finding myself signed out of the app, I requested a one-time sign-in link, believing it would sign me back in to my existing account. The app presents a single combined page titled "Sign up / Sign in"; after I entered my existing account's email address, it displayed "Creating Account" and then instructed me to click the emailed link "to log in." The link never arrived.`
  > `I appealed the same day (Ticket #1497973) and, at the support team's invitation, supplemented the appeal on November 19 with the facts above, including the explanation that any duplicate record under my email could only be the product of that combined sign-in/sign-up page: same person, same email, same bank account, and no purchase or reward ever made through any such record.`
  > `6. Screenshots of the app's combined "Sign up / Sign in" flow (Exhibit I of the attachment packet — stills from Gustavo's November 25, 2026 screen recording of the same flow used on November 17).`
* **How Capital One exploits it:** Before this complaint, Amanda's November 21 denial quoted only a boilerplate Terms paragraph and cited no factual finding. Now Gustavo's **own narrative and exhibits** hand Capital One four weapons on a tray:
  1. **Direct admission of an account-creation submission:** Exhibit I screen (1) literally displays **`"you need to create an account"`** (`case-file.md`), and the narrative admits the app displayed **`"Creating Account"`** — yet he proceeded anyway, and then submitted `capitalone@aylons.com` through that exact creation flow a **second time on November 25** (after termination) to record Exhibit I!
  2. **Self-contradiction between Exhibit F and Exhibit I:** Per `case-file.md`, the November 19 supplement (`Exhibit F`) was sent four days *before* Gustavo's November 23 wording correction and used the superseded statement **`"nothing on that page told me which flow I was in"`** — which is directly contradicted by `"you need to create an account"` in his own `Exhibit I` in the exact same PDF!
  3. **False characterization of what was sent on November 19:** Saying he `"supplemented the appeal on November 19 with the facts above"` is demonstrably untrue against `Exhibit F`, because the verbatim UI quotes (`"Sign up / Sign in"`, `"Creating Account"`, `"to log in"`) were added on November 25 (`case-file.md`) from a post-termination screen recording.
  4. **Falsifiable exclusivity claim (`"could only be the product of that combined sign-in/sign-up page"`):** His own mail history shows prior magic-link logins on **August 4** and **October 13, 2026** alongside Capital One OAuth (`case-file.md`), with the October 14 `"Account verification issue / Bank Linking"` email landing the day after the October 13 magic link — and he lives at the same address as a second active account holder (Hiển Anh). Capital One's timestamps can effortlessly falsify `"could only be the product of"` November 17, AND question how an uncompleted November 17 magic-link attempt could even carry the `"same bank account."`
* **Response paragraph Capital One would write:**
  > *Mr. Bruno's complaint and attached exhibits confirm both the factual inaccuracy of his prior appeal and that he initiated an account-creation flow for an already-registered email address. In his November 19, 2026 support submission (Exhibit F), Mr. Bruno represented that "nothing on that page told me which flow I was in." Yet his own Exhibit I — captured on November 25, 2026, seven days after account termination — explicitly displays the prompt "you need to create an account" directly above the email field, and his narrative acknowledges the app displayed "Creating Account." Furthermore, his assertion that any duplicate-account indicator "could only be the product of" his November 17 interaction overlooks his account's broader authentication and activity history, including prior sign-in methods and account-linking activity. Under Section 6.8 of our Terms of Service, Capital One Shopping may terminate accounts and forfeit rewards when, in its sole discretion, it detects multiple or duplicate accounts or other suspicious or inconsistent activity.*
* **Concrete fix:**
  1. **Remove Exhibit I from the attachment packet** unless you explicitly quote and confront `"you need to create an account"` in the narrative; post-termination screenshots displaying `"you need to create an account"` help Capital One more than Gustavo.
  2. Replace ¶2–¶3's overreaching sentences with strictly accurate, non-retroactive wording:
     > `On November 17, 2026, finding myself signed out of the Capital One Shopping app and unable to complete my usual Capital One sign-in, I requested a one-time sign-in link in the app, believing it would sign me back in to my existing account. I was genuinely confused by the app's combined "Sign up / Sign in" screen, which mixes account-creation language with "log in" instructions. The emailed link never arrived.`
     > `On November 18, 2026, Capital One Shopping terminated my account via an email listing only generic categories of possible violations. I appealed the same day (Ticket #1497973, ref. 91450G-YYEEJ). After support acknowledged an open investigation that evening, I supplemented my appeal on November 19 with my October 14 verification notice, my documented rewards confirmations, and a conditional explanation: if Capital One's records show a duplicate record under my email address, the only event I am aware of that could explain it is my mistaken use of the app's combined sign-in/sign-up screen while trying to log in — with no purchase or reward ever made through any second record.`
  3. Because `Exhibit F` is already in Capital One's hands, add one candid parenthetical if Exhibit F is attached (and if it indeed says `"nothing on that page told me"` — **Missing Fact #5**): `(I have since clarified that while the combined page does contain cues, the mixed prompts genuinely confused me.)`

---

### 1.3 [BLOCKER] Treating provisional `"processing"` notices as `"rewards I had earned (not less than $127.56)"` — while returns are unchecked and the 30–90 day waiting period is hidden — hands Capital One a fatal merits and math rebuttal

* **Targeted text (`complaints-pack.md`, Narrative ¶1, CFPB "Fair resolution," and IL AG short description):**
  > `Its own confirmation emails show $127.56 in rewards processed on completed purchases between August 11 and October 30, 2026.`
  > `pay or redeem the rewards I had earned (not less than $127.56)`
  > `forfeited all rewards I had earned — $127.56 documented in the company's own confirmation emails — including rewards earned before any alleged violation`
* **How Capital One exploits it:** The case record explicitly admits `$127.56` comes from `"processing your rewards"` notices — **`"NOT a confirmed redeemable balance"`** (`case-file.md`) — and that Gustavo returns purchases frequently in general while **nobody has verified which of the seven tracked purchases were returned** (`SPEC.md`). Moreover, calculating from the seven confirmation dates to November 18, 2026:
  * Only **$64.64** (Aug 11 Home Depot $50.00 [99 days]; Aug 12 Temu $14.64 [98 days]) had passed the 90-day waiting period;
  * **$50.85** (Aug 31 eBay $0.53 [79 days]; Oct 15 eBay $0.32 [34 days]; Oct 16 eBay $50.00 [33 days]) was inside the 30–90 day waiting window;
  * **$12.07** (Oct 24 eBay $9.99 [25 days]; Oct 30 eBay $2.08 [19 days]) had not even reached 30 days.
  
  By omitting the 30–90 day waiting period from the CFPB narrative and demanding `"the rewards I had earned (not less than $127.56)"` (and asserting in the IL AG short text `"including rewards earned before any alleged violation"` when he does not even know the alleged violation date, and his Aug 4 magic link predates *all seven* purchases!), Gustavo invites Capital One to demolish his numbers on two fronts: (a) provisional processing notices are expressly contingent on merchant confirmation and non-return (**ASSUMPTION:** standard waiting-period terms for pending shopping rewards); and (b) if merchant feeds show *even one* returned or cancelled order among the seven — or a high return ratio across tracked purchases — Capital One simultaneously shreds his `$127.56` figure, impeaches `"completed purchases"`, and gains a clean **§6.8 `"pattern of returning products"`** termination ground!
* **Response paragraph Capital One would write:**
  > *Mr. Bruno's demand for "not less than $127.56" mischaracterizes provisional "processing your rewards" notifications as confirmed, vested cash balances. As stated in those notifications and our Terms of Service, tracked rewards are subject to a 30–90 day validation period to confirm merchant settlement and verify that qualifying purchases were not returned, cancelled, or otherwise ineligible. More than half of the $127.56 referenced by Mr. Bruno derives from October 2026 transactions that remained within or below the validation window as of November 18, 2026 [and our merchant reporting reflects returned/cancelled orders on tracked transactions — if applicable under ASSUMPTION]. Under Sections 2.2 and 6.8 of the Terms of Service, upon account termination for policy violations or suspicious activity — including a pattern of product returns — all pending and earned Shopping Rewards are forfeited.*
* **Concrete fix:**
  1. **Before filing**, audit every one of the seven tracked orders (Home Depot Aug 11, Temu Aug 12, and all five eBay orders) in merchant accounts to confirm none were returned, cancelled, or refunded (**Missing Fact #1**). Adjust the dollar figure if any were returned.
  2. Restore the waiting-period disclosure and itemize the seven transactions in the CFPB narrative — turning the 98–99 day age of the August orders into an offensive point rather than a hidden liability:
     > `Capital One Shopping's own "processing your rewards" confirmation emails document seven tracked purchases totaling $127.56: $50.00 (The Home Depot, Aug 11, 2026), $14.64 (Temu, Aug 12), $0.53 (eBay, Aug 31), $0.32 (eBay, Oct 15), $50.00 (eBay, Oct 16), $9.99 (eBay, Oct 24), and $2.08 (eBay, Oct 30). By November 18, 2026, $64.64 of those rewards had already passed the stated 30–90 day waiting period, while the remaining $62.92 was still within or approaching that window. [Add only after verifying: None of these seven purchases were returned or cancelled.]`
  3. In the IL AG short description, **delete** `"including rewards earned before any alleged violation"` and replace `"all rewards I had earned — $127.56 documented in the company's own confirmation emails"` with `"all pending and earned rewards, including $127.56 documented in the company's own rewards-processing confirmation emails"`.

---

### 1.4 [BLOCKER] The affirmative-facts paragraph (`line 37`) creates four unforced falsification and telemetry-audit traps (VPN/extension logs, uncertain gift-card history, household Temu account, and reseller discretion)

* **Targeted text (`complaints-pack.md`, Narrative ¶5):**
  > `For the record: I am the only person who has ever used this account. Every purchase credited to it was for my household's personal use; I have never bought anything through it for resale. I have never redeemed a gift card from it. And I accessed it only through the company's own app and website, using the sign-in methods the company itself offered me.`
* **How Capital One exploits it:** To be precise, this paragraph does **not** explicitly admit VPN use, automation tooling, frequent returns, or a second household account — instead, it does something arguably worse: it makes **sweeping, unverified affirmative representations** that *bait* Capital One's telemetry team into auditing every one of those hidden exposures, while telegraphing which §6.8 clauses the customer is conspicuously *not* denying:
  1. **`"And I accessed it only through the company's own app and website, using the sign-in methods the company itself offered me."`**
     * Admits plural **`"sign-in methods"`**, immediately directing the reviewer to his undisclosed August 4 and October 13 magic-link sign-ins alongside Capital One OAuth (`case-file.md`).
     * Excludes the browser extension — even though a Capital One Shopping extension was installed in `felix-browser` on **October 28, 2026** for a test (`case-file.md`, `SPEC.md`) and it is unknown whether he ran the extension on his desktop (**Missing Fact #4**).
     * Baits an IP/network audit: his desktop browsing regularly exits via his own VPS through FoxyProxy (`case-file.md`; `SPEC.md`: `"UNKNOWN whether any Shopping session used that exit"`). If *any* Shopping session — or `felix-browser` — hit Capital One from a datacenter/VPS IP (**ASSUMPTION:** Capital One logs client IPs and classifies hosting/VPS ASNs as VPN/proxy traffic), Capital One gets an open-and-shut **§6.8 `"accessing the Services through a VPN"`** violation without ever having to argue duplicate accounts!
  2. **`"I have never redeemed a gift card from it."`**
     * Flatly overstates Gustavo's own candid statement in `case-file.md`: **`"he never redeemed eGift cards recently and possibly never"`**. Turning `"possibly never"` into `"I have never"` in a federal complaint is a fatal trap: if Capital One's ledger shows a single historical redemption (even years old or deleted from Gmail), his credibility across the entire filing evaporates.
  3. **`"Every purchase credited to it was for my household's personal use; I have never bought anything through it for resale."`**
     * Mentioning **`"my household"`** puts a spotlight directly onto `4935 N Kenmore Ave, Chicago, IL 60640`, where his wife **Hiển Anh** operates her own much more heavily used Capital One Shopping account, especially on **Temu** — a merchant on which Gustavo also earned $14.64 on August 12 (`case-file.md`; `SPEC.md`). If Capital One's risk engine correlates accounts by residential address, shared IP, device, or payment instrument (**ASSUMPTION**), checking `"my household"` hands them a far stronger `"multiple or duplicate accounts"` / household-risk justification — and puts Hiển Anh's account in the line of fire.
     * Denying subjective resale intent (`"never bought anything through it for resale"`) misses the actual contract standard: **§2.2** bars **`"suspected reseller behavior (their or a merchant's discretion)"`** and **§6.8** bars **`"activity resembling reseller behavior"`** in Capital One's **`"sole discretion"`** (`SPEC.md`). Buying multiples of electronics (development boards, servos, sensors) across five eBay purchases lets Capital One rely on objective appearance without ever having to prove he resold a single board.
  4. **Conspicuous silence:** Checking off five §6.8 defenses while remaining dead silent on VPN/proxy routing, return rates, and relay/alias email (`capitalone@aylons.com`) immediately tells a seasoned fraud analyst where to dig.
* **Response paragraph Capital One would write:**
  > *Mr. Bruno's affirmative statements regarding his account activity do not alter our determination under the Terms of Service. First, Sections 2.2 and 6.8 do not require Capital One Shopping to prove subjective intent to resell or establish confirmed fraud; they expressly authorize termination and reward forfeiture in our sole discretion upon detecting activity "resembling reseller behavior," VPN or proxy access, patterns of returns, multiple or linked accounts, or other activity inconsistent with our Terms. Second, while Mr. Bruno states he accessed the service only through our app and website using our sign-in methods, our review considers technical, network, device, authentication, and household-level risk indicators across the full account lifecycle [including datacenter/proxy access, dual authentication pathways, or multi-account household linkages where reflected in internal logs — ASSUMPTION]. [If any historical redemption exists: Additionally, our records do not align with Mr. Bruno's unqualified statement that he never redeemed a gift card.] To preserve the integrity of our fraud-prevention controls, we do not disclose specific proprietary detection signals.*
* **Concrete fix:** **Delete paragraph 5 (`line 37`) in its entirety.** Do not volunteer unprompted denials of uncharged §6.8 categories. Keep the narrative's discipline squarely on Capital One's refusal to state a basis or provide a balance, and reserve targeted, verified rebuttals for the response round once Capital One commits to a ground.

---

### 1.5 [SHOULD-FIX] The §17.1 closing sentence (`line 39`) concedes Capital One's termination authority and quotes unverified secondary-source text

* **Targeted text (`complaints-pack.md`, Narrative ¶6):**
  > `The company may believe its Terms permit termination without explanation, but its own clause limits termination to reasons "not prohibited by law" — and a reason that is never stated cannot be evaluated against that limit, by me or by the Bureau.`
* **How Capital One exploits it:**
  1. **Unverified quotation:** `SPEC.md` explicitly records that §17.1 is known only **`"(as summarized in secondary sources)"`**. Putting `"not prohibited by law"` inside quotation marks without reading the live Terms invites Capital One to point out a misquote or wrong section citation (**Missing Fact #2**).
  2. **Self-defeating legal concession:** Even if verbatim, `"for any reason not prohibited by law"` is an **at-will reservation**, not a disclosure mandate (**ASSUMPTION:** general contract construction). Gustavo alleges *zero* legally prohibited motives (no protected-class discrimination, no statutory retaliation). Meanwhile, he concedes Capital One's broad termination power, letting Capital One quote §§2.2 (`"cancel at any time without notice"`), 6.8 (`"sole discretion"`), and 17.1 right back at him while citing anti-fraud confidentiality (**ASSUMPTION**) to justify not stating the exact trigger.
* **Response paragraph Capital One would write:**
  > *As Mr. Bruno acknowledges, the Capital One Shopping Terms of Service permit termination at any time for any reason not prohibited by law (§17.1) and without prior notice (§2.2), and expressly provide for the forfeiture of pending and earned rewards upon termination for activity determined in our sole discretion to be inconsistent with our Terms (§6.8). Mr. Bruno has identified no unlawful basis for the closure, and nothing in our Terms requires disclosure of proprietary risk-review findings or fraud-detection criteria, which we keep confidential to prevent circumvention of platform safeguards. Our Senior Manager reviewed Mr. Bruno's appeal on November 21, 2026 and confirmed the closure complied with our Terms.*
* **Concrete fix:** **Delete** the second sentence of ¶6 (`"The company may believe... or by the Bureau."`). Replace with a factual consumer-protection closing aimed at unexplained forfeiture and refusal to account for the balance:
  > `Capital One Shopping has forfeited rewards documented in its own confirmation emails while refusing either to provide an itemized balance as of termination or to state any factual basis for invoking a fraud-forfeiture clause.`

---

### 1.6 [SHOULD-FIX] Overselling the October 14 `"Bank Linking"` email + leaving the three-email footprint unexplained hands Capital One easy secondary grounds

* **Targeted text (`complaints-pack.md`, Narrative ¶1 & ¶4):**
  > `I held a Capital One Shopping account (capitalone@aylons.com) in connection with my Capital One bank accounts. On October 14, 2026, Capital One Shopping completed a review of my account and unlocked gift-card redemption.`
  > `did not address the company's own October 14 account review`
* **How Capital One exploits it:**
  1. **Exhibit B undercuts the "clean bill of health" framing:** `case-file.md` shows the October 14 email was specifically an **`"Account verification issue / Bank Linking"`** notice (`"we verified your account… if you didn't connect your account, contact us"`), arriving the day after the October 13 magic-link sign-in. Capital One can easily quote Exhibit B itself to show that October 14 was a limited bank-linking/identity verification — NOT a waiver of §6.8 compliance — and note that four of the seven rewards ($62.39) plus subsequent activity occurred *after* October 14.
  2. **Three-email footprint resembles §6.8 `"email relay services"`:** Across the complaint and attachment packet, Capital One sees `capitalone@aylons.com` (account email), `gustavo@aylons.com` (support ticket & Claim Notice contact email), and `gustavo@aylons.com.br` (mailbox headers on Exhibit A per `case-file.md`). Without a brief explanation, `capitalone@aylons.com` forwarded to `.com.br` looks textbook like a per-merchant alias/relay address — an enumerated **§6.8** trigger (`"disposable email addresses or email relay services"`).
* **Response paragraph Capital One would write:**
  > *Mr. Bruno misconstrues our October 14, 2026 email (Exhibit B), which confirmed completion of an account-linking/identity verification check and enabled gift-card redemption functionality. That verification did not audit or waive ongoing compliance with Section 6.8, nor did it insulate the account from subsequent review based on post-October 14 activity or other policy indicators — including email-address routing and alias configurations across multiple addresses (`capitalone@aylons.com`, `gustavo@aylons.com`, `gustavo@aylons.com.br`) that may resemble relay services under Section 6.8.*
* **Concrete fix:** Describe Exhibit B accurately (`"completed an account-verification and bank-linking review of my account and unlocked gift-card redemption"`), and add one concise clarifying phrase on first mention of the email: `(capitalone@aylons.com, a personal address on my own family domain aylons.com, where I also use gustavo@aylons.com)`.

---

### 1.7 [ACCEPTABLE RISK] Disclosing the §31.9 Claim Notice inside the CFPB complaint (`line 39`)

* **Targeted text (`complaints-pack.md`, Narrative ¶6):**
  > `I have also sent the company a formal Claim Notice under Section 31.9 of its Terms of Service by certified mail (November 25, 2026).`
* **How Capital One exploits it:** Signaling a formal pre-arbitration Claim Notice alerts the CFPB compliance team to involve Legal (**ASSUMPTION**), which can occasionally prompt a tight, defensive response (`"this matter is being handled through our formal dispute-resolution process"`) rather than an informal customer-service goodwill credit.
* **Response paragraph Capital One would write:**
  > *Capital One notes that Mr. Bruno states he mailed a pre-arbitration Claim Notice under Section 31.9 of our Terms of Service on November 25, 2026. Upon receipt of that notice at our designated Plano, Texas address, Capital One Shopping Holdings, LLC will address Mr. Bruno's formal claim through the dispute-resolution procedures set forth in Section 31 of our Terms.*
* **Why no deletion is needed (minor wording/timing fix only):** **Keep the reference, but fix the date and wait for delivery.** For a $127.56 dispute, the credible threat of §31.9 arbitration (where company arbitration filing fees typically dwarf $127.56 — **ASSUMPTION**) is Gustavo's primary economic lever; hiding it forfeits leverage, while the risk of Legal handoff is worth taking *once Legal actually has the letter*. **Concrete fix:** Wait for the USPS delivery scan (~Nov 30), then update the sentence to:
  > `I have also sent Capital One Shopping Holdings, LLC a signed Claim Notice under Section 31.9 of its Terms of Service (dated November 23, 2026; mailed November 25, 2026 via USPS Certified Mail article 9589 0710 5270 3699 9197 42, delivered [DATE]).`

---

## 2. Chair Two: CFPB Analyst / Portal Reviewer

*Perspective: CFPB intake analyst reviewing a one-shot complaint submission (since the Bureau generally rejects duplicate complaints on the same issue). Goal: check product/jurisdiction fit, clarity and realism of requested relief, factual completeness, chronology, and whether the attachments actually prove what the narrative claims.*

### 2.1 [BLOCKER] Wrong product and issue framing (`"Checking or savings account"` / `"closing an account"`) risks misrouting or dismissal on a one-shot submission

* **Targeted text (`complaints-pack.md`, CFPB Form choices & Narrative ¶1):**
  > `Company: Capital One`
  > `Product: there is no "shopping rewards" category. Closest fit: "Checking or savings account" (the Shopping account was held and accessed through his Capital One bank relationship), issue along the lines of account closing / closing an account, if offered. The narrative below carries the substance regardless of category.`
  > `I held a Capital One Shopping account (capitalone@aylons.com) in connection with my Capital One bank accounts.`
* **Analyst critique:** This framing is inaccurate and creates immediate intake friction (**ASSUMPTION:** CFPB screens and routes complaints by selected product and evaluates whether the issue concerns a consumer financial product or service).
  * No checking or savings account was closed; `case-file.md` confirms Gustavo's bank accounts and cards are unaffected.
  * The counterparty is `Capital One Shopping Holdings, LLC`, an online retail shopping-rewards portal, not Capital One, N.A. — yet the CFPB narrative never names the LLC and never clarifies that the bank accounts remain open.
  * Asserting `"The narrative below carries the substance regardless of category"` is wishful thinking: a mismatched product selection routes the complaint to the wrong compliance desk and gives the company a clean scope defense on a **one-shot** submission.
* **Concrete fix:** Inspect the actual CFPB portal company and product menus (**Missing Fact #9**) before submitting. If a closer category exists (e.g., credit card rewards / prepaid / other financial service, if offered and truthful), evaluate it; if not, treat the **Illinois AG** as the primary regulatory channel (state consumer-fraud bureaus squarely cover retail rewards programs — **ASSUMPTION**) rather than forcing a shopping portal into `"Checking or savings account"`. If submitted to CFPB, explicitly name `Capital One Shopping Holdings, LLC` and state in sentence 1 that his Capital One bank accounts remain open and unaffected.

---

### 2.2 [BLOCKER] Multiple assertions in the narrative are unproven by — or flatly contradicted by — the attached exhibits (`Exhibits A, B, E, F, I`)

* **Targeted text (`complaints-pack.md`, Narrative ¶1–¶3, ¶5–¶6 & Attachments #4, #6):**
  > `Its own confirmation emails show $127.56 in rewards processed on completed purchases between August 11 and October 30, 2026.`
  > `On November 17, 2026, finding myself signed out of the app, I requested a one-time sign-in link, believing it would sign me back in to my existing account. The app presents a single combined page titled "Sign up / Sign in"; after I entered my existing account's email address, it displayed "Creating Account" and then instructed me to click the emailed link "to log in." The link never arrived.`
  > `at the support team's invitation, supplemented the appeal on November 19 with the facts above`
  > `I have never redeemed a gift card from it.`
  > `its own clause limits termination to reasons "not prohibited by law"`
  > `4. The seven rewards-processing confirmation emails (or a one-page summary listing them).`
  > `6. Screenshots of the app's combined "Sign up / Sign in" flow (Exhibit I of the attachment packet — stills from Gustavo's November 25, 2026 screen recording of the same flow used on November 17).`
* **Exhibit-by-exhibit evidentiary audit:**
  1. **Exhibit I does NOT prove what happened on November 17 — and contradicts the narrative's omissions:** Exhibit I consists of stills from a **November 25** recording taken *after* termination (`case-file.md`). Post-termination app behavior for a terminated email does not prove pre-termination app behavior on November 17, nor does it prove `"The link never arrived."` Worse, `case-file.md` lists only three stills in Exhibit I — `(1) "Sign up / Sign in" ("you need to create an account," one email field)`, `(2) capitalone@aylons.com entered`, `(3) "Check Your Email… Click the link in your email to log in" / "Re-Send Magic Link"` — meaning (a) Exhibit I visibly prints **`"you need to create an account"`** (omitted from the narrative), and (b) it is not even confirmed that a `"Creating Account"` frame exists in Exhibit I (**Missing Fact #5**)!
  2. **Exhibit F contradicts `"supplemented the appeal on November 19 with the facts above"`:** The November 19 email (`Exhibit F`) did *not* contain the verbatim quotes from ¶2 (`"Sign up / Sign in"`, `"Creating Account"`, `"to log in"`), which were added on November 25 (`case-file.md`). Worse, per `case-file.md` (Nov 23 wording correction), `Exhibit F` used the superseded phrasing **`"nothing on that page told me which flow I was in"`**, colliding head-on with `Exhibit I`'s `"you need to create an account"`.
  3. **Exhibit E may not prove `"at the support team's invitation"`:** `case-file.md` summarizes Britney's November 18 email (`Exhibit E`) only as `"request received, under investigation, review goal 7–10 business days"`. Unless `Exhibit E` explicitly invited additional details (**Missing Fact #5**), `"at the support team's invitation"` is unsupported by the exhibit.
  4. **Exhibit A does NOT prove `"completed purchases"` or vested `$127.56`:** `case-file.md` states Exhibit A is a `"table + salient lines"` of `"processing your rewards"` notices — NOT confirmed redeemable balances, NOT verified against returns (**Missing Fact #1**), and weaker as excerpts than full unedited emails showing headers and waiting-period terms (**Missing Fact #5**).
  5. **Exhibit B does NOT prove a general compliance clearance:** It is a `"Bank Linking"` / `"Account verification issue"` notice (`case-file.md`), not a broad policy audit.
  6. **Zero documentary support for ¶5 (`"never redeemed"`) and ¶6 (`"not prohibited by law"`):** No Terms of Service excerpt is attached anywhere in Exhibits A–I, the §17.1 quote comes from `"secondary sources"` (`SPEC.md`), and `"never redeemed"` contradicts Gustavo's own `"possibly never"` (`case-file.md`).
* **Concrete fix:** (a) Replace Exhibit A's excerpt table with full printouts of all seven confirmation emails plus a summary cover page; (b) verify `Exhibit E` and change `"at the support team's invitation"` to `"while support's investigation was open"` if no invitation appears; (c) never claim the Nov 19 supplement contained `"the facts above"`; (d) drop `Exhibit I` (or disclose its post-termination Nov 25 date and `"you need to create an account"` text transparently); (e) delete ¶5 (`"never redeemed"`) and the unverified §17.1 quote (or attach the verified operative Terms section if citing any clause).

---

### 2.3 [BLOCKER] Requested relief (`"Fair resolution"`) asks for remedies beyond the CFPB portal's reach and asserts an unexplained `"not less than $127.56"` floor

* **Targeted text (`complaints-pack.md`, CFPB "Fair resolution"):**
  > `Reinstate my original Capital One Shopping account with all earned rewards restored; or, in the alternative, provide an itemized statement of my full rewards balance as of November 18, 2026 and pay or redeem the rewards I had earned (not less than $127.56), together with a statement of the specific factual basis for the termination.`
* **Analyst critique:**
  * **Process mismatch:** The CFPB complaint portal forwards the consumer's narrative to the company for a response; it does not adjudicate contract disputes, issue injunctions compelling a private rewards platform to reinstate a user, or order disclosure of proprietary fraud triggers (**ASSUMPTION:** standard CFPB complaint-resolution scope). Copying legal-demand phrasing (`"or, in the alternative"`, `"together with"`) from `claim-notice.md` into the CFPB `"Fair resolution"` box makes the ask look rigid and unrealistic.
  * **Unexplained `"not less than $127.56"`:** Nowhere in the CFPB narrative does Gustavo claim he earned *more* than `$127.56` or explain why the balance could exceed `$127.56` (e.g., earlier unrecorded rewards or purchases between Oct 30 and Nov 18). Meanwhile, he hasn't excluded pending waiting-period amounts or checked for returns. To an analyst, `"(not less than $127.56)"` reads like arbitrary padding.
* **Concrete fix:** Replace CFPB `"Fair resolution"` (and mirror in IL AG `"Relief sought"`) with clear, realistic, portal-appropriate relief:
  > `Provide an itemized accounting of my Capital One Shopping rewards balance (both pending and earned) as of November 18, 2026, including the status of the seven confirmed rewards totaling $127.56; reinstate my account with all verified rewards restored, or pay out/allow redemption of all verified rewards on non-returned purchases; and provide a plain-language explanation of the specific policy violation or factual basis for terminating my account and forfeiting my rewards.`

---

### 2.4 [SHOULD-FIX] Material omissions and chronology gaps weaken this one-shot submission

* **Targeted text (`complaints-pack.md`, Narrative ¶1–¶3 & ¶6):**
  > `Its own confirmation emails show $127.56 in rewards processed on completed purchases between August 11 and October 30, 2026.`
  > `On November 17, 2026, finding myself signed out of the app, I requested a one-time sign-in link, believing it would sign me back in to my existing account.`
  > `I appealed the same day (Ticket #1497973)`
  > `I have also sent the company a formal Claim Notice under Section 31.9 of its Terms of Service by certified mail (November 25, 2026).`
* **Analyst critique — what is missing from this single shot:**
  1. **No itemization of the seven rewards — hiding Gustavo's strongest fact:** Without listing dates, merchants, and amounts, an analyst cannot tell whether `$127.56` is one recent pending order or seven purchases spanning three months. Listing them reveals immediately that **$64.64** (Aug 11 Home Depot $50.00; Aug 12 Temu $14.64) was **98–99 days old** on November 18 — already past Capital One's own 30–90 day window!
  2. **Chronology gap on November 17 (missing failed OAuth login):** The narrative never explains *why* Gustavo requested an email magic link instead of logging in through his Capital One bank credentials (`case-file.md`: OAuth failed with `"loading"`). Without that step, using an email link looks arbitrary.
  3. **Missing November 18 `"investigating"` reply (`Exhibit E`):** The narrative jumps from the Nov 18 appeal to the Nov 19 supplement `"at the support team's invitation"` without ever mentioning Britney's Nov 18 evening email stating an investigation was opened (`7–10 business days`).
  4. **Missing tracking/identifying metadata:** Omits `Capital One Shopping Holdings, LLC`, support reference `91450G-YYEEJ`, Certified Mail article `9589 0710 5270 3699 9197 42`, Claim Notice letter date (`November 23, 2026`), and USPS delivery proof (not yet delivered).
  5. **Unexplained email discrepancy across exhibits:** Narrative uses `capitalone@aylons.com`, contact email is `gustavo@aylons.com`, Exhibit A headers show `gustavo@aylons.com.br`.
* **Concrete fix:** Add the concise 7-reward breakdown (dates, merchants, amounts, waiting-period status), the Nov 17 failed OAuth step, Britney's Nov 18 acknowledgement, the exact entity/reference/tracking numbers, the one-line email explanation, and inline Exhibit references (`Exhibit A`–`Exhibit H`), and wait for USPS delivery proof before filing.

---

### 2.5 [SHOULD-FIX] Broken attachment inventory (`"six items"` vs. `"Same five items"`, wrong order, missing Exhibits D–F)

* **Targeted text (`complaints-pack.md`, CFPB Attachments & IL AG Attachments):**
  > `NOTE: all six items are already assembled, in this order, in the single attachment packet PDF (capital-one-complaint-attachment-packet-2026-11-25.pdf, 23 pages, Exhibits A–I) — upload that one file to each form instead of gathering the pieces.`
  > `Same five items as the CFPB list above.`
* **Analyst critique:** Three sloppy errors in two lines:
  1. The CFPB section lists **6** items, while the IL AG section still says **`"Same five items"`** (leftover before Exhibit I was added).
  2. The 23-page PDF actually contains **9 exhibits (`A–I`)**, NOT 6 — the list completely omits Exhibits **D** (Nov 18 appeal), **E** (Nov 18 support reply), and **F** (Nov 19 supplement).
  3. The PDF is **NOT** `"in this order"`: the list puts Termination → Denial → Oct 14 → Rewards → Claim Notice → Screenshots (`C, G, B, A, H, I`), whereas the PDF is ordered chronologically (`A` through `I` per `case-file.md` and `SPEC.md`).
* **Concrete fix:** Replace both attachment lists in `complaints-pack.md` with the exact exhibit index of the rebuilt packet (`Exhibits A–H`, or `A–I` if Exhibit I is kept after fixing), in actual PDF order, and cite exhibit letters inline in the complaint narrative.

---

### 2.6 [SHOULD-FIX] Illinois AG form fields and short description omit the account email (`capitalone@aylons.com`) and drop the link to Amanda's duplicate-account citation

* **Targeted text (`complaints-pack.md`, IL AG Form fields & Short description):**
  > `- Business: Capital One Shopping / Capital One Shopping Holdings, LLC — PO Box 269030, Plano, TX 75026-9030 — capitaloneshopping.com`
  > `Capital One Shopping terminated my rewards account on November 18, 2026 without stating any specific reason, and on November 21, 2026 refused my appeal and forfeited all rewards I had earned — $127.56 documented in the company's own confirmation emails — including rewards earned before any alleged violation and after the company's own October 14, 2026 review of my account unlocked redemption. The only event I am aware of that could have produced a duplicate-account flag is one produced by the company's own app...`
* **Analyst critique:**
  1. If Gustavo uses the short description on the Illinois AG portal, **`capitalone@aylons.com` appears nowhere** in the form fields (`lines 62–65`) or the short text (`line 71`) — forcing Capital One and the AG mediator to hunt inside the PDF to identify the account!
  2. Line 71 never mentions that Amanda's November 21 denial quoted a boilerplate Terms paragraph on referral fraud and duplicate accounts — so pivoting abruptly to `"could have produced a duplicate-account flag"` looks completely unprompted (or like a spontaneous confession of duplicate accounts).
  3. Line 71 also omits Ticket `#1497973` / `ref. 91450G-YYEEJ` and repeats the unsupported `"all rewards I had earned"` and `"before any alleged violation"` claims.
* **Concrete fix:** Add `Account email: capitalone@aylons.com` to the IL AG form fields, and replace the short description (`line 71`) with:
  > `On November 18, 2026, Capital One Shopping (Capital One Shopping Holdings, LLC) terminated my rewards account (capitalone@aylons.com) without stating a specific reason, and on November 21, 2026 denied my appeal (Ticket #1497973, ref. 91450G-YYEEJ) and forfeited all pending and earned rewards — including $127.56 documented across seven company confirmation emails (Aug–Oct 2026, $64.64 past the 30–90 day waiting period) — even though the company verified my account and unlocked gift-card redemption on October 14, 2026. The denial quoted a boilerplate Terms paragraph about referral fraud and duplicate accounts without stating what I allegedly did. If the company's records show a duplicate entry under my email, the only event I am aware of is my mistaken use on November 17, 2026 of the app's combined "Sign up / Sign in" screen while trying to log back in; I never intended a second account and never transacted through any second record. The company has refused to provide an itemized rewards balance or any factual basis for termination and forfeiture.`

---

## 3. Chair Three: The Complainant's Own Strategist, Being Honest

*Perspective: Candid internal advisor who wants Gustavo to actually get his $127.56 (or account) back without blowing up his credibility, his one-shot CFPB leverage, or his wife's account.*

### 3.1 [BLOCKER] Filing BOTH complaints today (November 25) — before basic fact verification, before Hiển Anh cashes out, and before the Claim Notice is even delivered — is strategically premature

* **Targeted text (`complaints-pack.md`, Status, Narrative ¶6 & Notes for Gustavo):**
  > `Status: DRAFTS READY. Nothing submitted.`
  > `I have also sent the company a formal Claim Notice under Section 31.9 of its Terms of Service by certified mail (November 25, 2026).`
  > `- Both are free to file; neither is gated by the §31.9 30-day clock (arbitration is — earliest filing is delivery + 30 days; USPS estimated delivery Nov 30, 2026, so ~Dec 30, 2026).`
* **Honest strategic assessment:** Yes, neither regulator is *legally* gated by §31.9, and getting a ~15-day CFPB reply before the ~Dec 30 arbitration date sounds appealing on paper. In reality, filing today is a bad trade for four concrete reasons:
  1. **You are firing your one-shot CFPB bullet while sitting on live unverified landmines.** Calling `"which tracked purchases he returned"` `"readiness only, not filing blockers"` (`case-file.md`) is backwards — checking seven orders on Home Depot, Temu, and eBay takes 15 minutes and prevents total humiliation if any item was returned! Likewise, verifying the verbatim text of Terms §§2.2, 6.8, and 17.1, checking `Exhibits E and F`, and checking FoxyProxy/VPS logs takes less than an hour.
  2. **You are putting Hiển Anh's active rewards balance at unnecessary risk.** She has the household's heavier Capital One Shopping account, especially on Temu (`case-file.md`). Escalating `4935 N Kenmore Ave, Chicago, IL 60640` to federal and state regulators *today* triggers human fraud scrutiny of the household before she has redeemed whatever rewards she currently holds (**Missing Fact #8**). Let her cash out first!
  3. **You risk hardening Capital One's position before Legal even opens the Claim Notice.** USPS estimates delivery on **November 30**. A §31.9 pre-arbitration Claim Notice goes to Legal/dispute intake, where settling a $127.56 dispute is vastly cheaper than paying consumer arbitration fees (**ASSUMPTION**). Firing a misclassified `"Checking or savings account"` CFPB complaint five days *before* Legal receives the letter (a) creates an awkward clash with the Claim Notice's own line `"I am also preparing complaints"` (`claim-notice.md`), (b) lacks proof of Claim Notice delivery, and (c) invites front-line CFPB compliance to lock in a formal written denial on the regulatory record *before* Legal evaluates a quiet $127.56 payout (**ASSUMPTION**).
  4. **You give up sequencing value by firing both agencies at once.** The Illinois AG has clean consumer-fraud jurisdiction over a shopping-rewards forfeiture and isn't a strict one-shot bank-product portal (**ASSUMPTION**). Waiting until USPS delivery (~Nov 30) — and ideally 10–14 days into the 30-day §31.9 window to see if Legal responds, or filing Illinois AG first while holding the one-shot CFPB shot in reserve — strictly dominates filing both today.
* **Concrete fix:** Change `Status: DRAFTS READY` to `Status: HOLD FOR PRE-FILING CHECKLIST & DELIVERY SCAN`. Replace line 83 with:
  > `- Pre-filing gates before submitting either complaint: (1) verify none of the 7 tracked orders were returned/cancelled; (2) let Hiển Anh redeem any unredeemed Capital One Shopping rewards; (3) verify verbatim Terms §§2.2, 6.8, 17.1 and audit Exhibits A, E, F, and I; (4) wait for USPS Certified Mail delivery scan (~Nov 30) and add delivery proof to Exhibit H. Once delivered, consider giving Legal 10–14 days to respond to the §31.9 Claim Notice (or filing the Illinois AG complaint first while holding the one-shot CFPB filing until Legal's posture is clear and CFPB product fit is confirmed).`

---

### 3.2 [BLOCKER] The affirmative-facts paragraph (`line 37`) violates your own settled strategy and creates asymmetric downside for zero upside

* **Targeted text (`complaints-pack.md`, Narrative ¶5):**
  > `For the record: I am the only person who has ever used this account. Every purchase credited to it was for my household's personal use; I have never bought anything through it for resale. I have never redeemed a gift card from it. And I accessed it only through the company's own app and website, using the sign-in methods the company itself offered me.`
* **Honest strategic assessment:** `case-file.md` and `SPEC.md` nailed the right strategy: *"no item-by-item §6.8 rebuttal in the one-shot CFPB complaint (it rebuts charges nobody has made and hands them a menu)"* and *"do not volunteer rebuttals to items they never raise."* Then line 37 violated that exact rule by smuggling five §6.8 denials into one paragraph!
  * **Does it help?** Barely. Self-serving unverified denials (`"For the record: I never..."`) do not persuade a bank's fraud team to override automated telemetry, nor do they move a CFPB analyst who has no way to verify them.
  * **Does it expose?** Severely. It states `"never redeemed"` when Gustavo only remembers `"possibly never"` (`case-file.md`); it invites an access-method/VPN/extension log check (`"accessed it only through... sign-in methods"`) when FoxyProxy/VPS use is `"UNKNOWN"` (`SPEC.md`) and `felix-browser` installed the extension on Oct 28; it highlights `"my household"` when Hiển Anh runs a heavier account at the same address; it argues subjective resale intent against a `"suspected"` / `"resembling"` reseller clause; and its silence on returns and VPNs draws a bright arrow toward Gustavo's two weakest spots.
* **Concrete fix:** **Delete line 37 completely.** Follow your own rule in `SPEC.md`: aim rebuttals solely at the basis Capital One actually commits to in its written response.

---

### 3.3 [BLOCKER] Eight factual and documentary inconsistencies across the complaints, the mailed Claim Notice (`claim-notice.md`), and the case record (`case-file.md` / `SPEC.md`)

Because `claim-notice.md` was already mailed on November 25, the complaints must align truthfully with the underlying facts **without contradicting the mailed Claim Notice** — and must stop repeating or magnifying errors that slipped into the Claim Notice or earlier drafts.

| # | Targeted text (`complaints-pack.md`) | Inconsistency with `claim-notice.md` / `case-file.md` / `SPEC.md` | Concrete fix |
| --- | --- | --- | --- |
| 1 | `I have never redeemed a gift card from it.` (line 37) | `case-file.md` line 81: Gustavo actually stated `"he never redeemed eGift cards recently and possibly never"` — uncertain memory hardened into an unqualified absolute. | **Delete** line 37 entirely (if ever raised in a response round, qualify as `"to my knowledge and per my email records"`). |
| 2 | `The app presents a single combined page titled "Sign up / Sign in"; after I entered my existing account's email address, it displayed "Creating Account" and then instructed me to click the emailed link "to log in." ... supplemented the appeal on November 19 with the facts above` (lines 31–33) | `case-file.md` lines 13–14, 57, 64, 79: On Nov 18 he only said `"it may have been a sign-up page"`; the Nov 19 supplement (`Exhibit F`) did **not** include those quotes and instead used the superseded `"nothing on that page told me which flow I was in"`; those exact strings came from his **Nov 25** post-termination screen recording. (Note: `claim-notice.md` Fact 5 already awkwardly blended these quotes into the Nov 19 timeline, so do not compound it in the complaints.) | **Rewrite** ¶2–¶3 (see §1.2 fix) so the Nov 19 supplement is described accurately without claiming it included `"the facts above"`, and clearly separate Nov 17 from any Nov 25 app inspection. |
| 3 | Omits `"genuinely confused"` and `"you need to create an account"` (line 31) | `claim-notice.md` line 35 & `case-file.md` line 14 explicitly include Gustavo's Nov 23 wording correction (`"I was genuinely confused by that combined page"`; do not imply no cues existed), while `Exhibit I` screen 1 visibly displays `"you need to create an account"`. | **Restore** `"I was genuinely confused by the combined page"` (matching `claim-notice.md`), and either drop `Exhibit I` or acknowledge the conflicting `"you need to create an account"` / `"to log in"` copy directly. |
| 4 | `any duplicate record under my email could only be the product of that combined sign-in/sign-up page: same person, same email, same bank account` (line 33) | Overbroad and contradicts `case-file.md` line 80 (which softened the AG short text to `"The only event I am aware of"` because Aug 4 / Oct 13 magic links and the Oct 14 Bank Linking review suggest a pre-existing trigger — yet forgot to soften the CFPB narrative!). Also unsupported that an uncompleted Nov 17 flow carried the `"same bank account"`. | **Replace** with `"if the company's records show a duplicate record under my email, the only event I am aware of that could explain it is..."` and drop `"same bank account"` from the Nov 17 hypothetical. |
| 5 | `$127.56 in rewards processed on completed purchases` (line 29); `rewards I had earned (not less than $127.56)` (line 43); `all rewards I had earned — $127.56 ... including rewards earned before any alleged violation` (line 71) | `case-file.md` line 21 calls `$127.56` `"processing notices — NOT a confirmed redeemable balance"`; `claim-notice.md` line 31 discloses `"Some of these rewards were still within the stated 30–90 day waiting period"`; `SPEC.md` line 30 says returns are `UNKNOWN`; and because no violation date was ever stated (and Aug 4 magic link predates all 7 rewards), `"before any alleged violation"` is unprovable. | **Audit** all 7 orders for returns; restore the processing/waiting-period distinction and 7-item breakdown (highlighting $64.64 past 90 days); **delete** `"before any alleged violation"` from IL AG short text. |
| 6 | `by certified mail (November 25, 2026)` (line 39) | `claim-notice.md` line 13 is dated `November 23, 2026` (signed/mailed Nov 25) and line 49 says `"I am also preparing complaints..."`, clashing optically with filing on Nov 25 before Nov 30 delivery. | **Replace** with `"(dated November 23, 2026; mailed November 25, 2026 via USPS Certified Mail article 9589 0710 5270 3699 9197 42, delivered [DATE])"` after delivery scan lands. |
| 7 | `all six items are already assembled, in this order... Exhibits A–I` (line 53) vs. `Same five items as the CFPB list above` (line 78) | Internal contradiction (`six` vs. `five`) and contradicts `case-file.md` lines 78–79 & `SPEC.md` line 40 (actual packet has **9** exhibits `A–I` in chronological order, including Exhibits D, E, F omitted from the list). | **Sync** both lists to the exact exhibit inventory (`Exhibits A–H` or `A–I`) in actual PDF order. |
| 8 | `at the support team's invitation` (line 33); missing `ref. 91450G-YYEEJ` in CFPB narrative (line 33); missing `capitalone@aylons.com` in IL AG form fields & short text (lines 62–71) | `case-file.md` line 57 does not show Britney invited a supplement (**Missing Fact #5**); `claim-notice.md` includes `ref. 91450G-YYEEJ` and `capitalone@aylons.com`, which the respective complaint sections drop. | Verify `Exhibit E` and soften `"at the support team's invitation"` if absent; add `ref. 91450G-YYEEJ` to CFPB narrative; add `capitalone@aylons.com` to IL AG form fields and short text. |

---

### 3.4 [SHOULD-FIX] The §17.1 closing argument (`line 39`) is overreach built on an unverified quote and fights on Capital One's strongest ground

* **Targeted text (`complaints-pack.md`, Narrative ¶6):**
  > `The company may believe its Terms permit termination without explanation, but its own clause limits termination to reasons "not prohibited by law" — and a reason that is never stated cannot be evaluated against that limit, by me or by the Bureau.`
* **Honest strategic assessment:** This sounds sharp internally, which is exactly why it's dangerous externally.
  1. **Unverified contract language:** `SPEC.md` explicitly notes §17.1 is only `"as summarized in secondary sources"`. Never put unverified text in quotation marks in a regulatory complaint.
  2. **Overreach on the law and the Bureau's role:** A clause permitting termination `"for any reason not prohibited by law"` does not create a right to an explanation or shift an affirmative burden onto Capital One to prove legality whenever an account is closed (**ASSUMPTION**). Nor is the CFPB an adjudicator that evaluates whether an unexplained shopping-portal termination satisfies a private contract's `"not prohibited by law"` clause (**ASSUMPTION**).
  3. **Wrong strategic target:** Arguing over Capital One's *termination* right fights on the company's fortress (§§2.2, 6.8, 17.1). The genuinely compelling consumer-protection grievance — especially before the Illinois AG — is **retroactive forfeiture of accrued rewards on completed purchases without an itemized balance or any stated factual violation**.
* **Concrete fix:** **Delete** the sentence and substitute the forfeiture/accounting closing from §1.5.

---

### 3.5 [SHOULD-FIX] Tone audit — no emotional ranting, but conspicuous attorney-impostor legalese and overconfident speculation weaken credibility

* **Targeted text (`complaints-pack.md`):**
  > `made no findings of fact` (Narrative ¶4, line 35; IL AG short, line 71)
  > `For the record:` (Narrative ¶5, line 37)
  > `The company may believe its Terms permit termination without explanation, but its own clause limits termination to reasons "not prohibited by law" — and a reason that is never stated cannot be evaluated against that limit, by me or by the Bureau.` (Narrative ¶6, line 39)
  > `or, in the alternative, ... (not less than $127.56), together with` (CFPB "Fair resolution," line 43)
  > `any duplicate record under my email could only be the product of that combined sign-in/sign-up page` (Narrative ¶3, line 33)
* **Honest strategic assessment:** Credit where due: despite Gustavo's `"I'm livid"` reaction (`case-file.md`), neither complaint reads as angry, abusive, or emotionally unhinged. The actual tone flaw is **attorney-impostor language**: demanding `"findings of fact"` from a customer-service manager, opening a paragraph with `"For the record:"`, copying `"or, in the alternative ... (not less than $127.56), together with"` from a legal pleading, and lecturing `"the Bureau"` about how to evaluate a contract clause while guessing what `"The company may believe"`. Experienced regulatory analysts and corporate escalations writers recognize pro se courtroom mimicry immediately; it makes a legitimate $127.56 consumer grievance look overly combative and hyper-lawyered (**ASSUMPTION**).
* **Concrete fix:**
  * Replace `"made no findings of fact"` with `"did not state what happened or identify any specific violation"` (lines 35 and 71).
  * Delete `"For the record:"` along with all of line 37.
  * Delete line 39's `"The company may believe..."` sentence.
  * Rewrite `"Fair resolution"` / `"Relief sought"` in plain consumer English without `"or, in the alternative"`, `"not less than"`, or `"together with"` (see §2.3 fix).
  * Replace `"could only be the product of"` with `"the only event I am aware of that could explain it is"`.

---

### 3.6 [ACCEPTABLE RISK] Written-only posture (`no calls`) paired with a listed phone number

* **Targeted text (`complaints-pack.md`, Header & Shared facts):**
  > `Gustavo submits both himself (written-only case; no calls).`
  > `gustavo@aylons.com — +1 872-529-5667`
* **Honest strategic assessment:** Executive escalations and pre-arbitration teams often prefer to settle small-dollar disputes with a quick phone call (**ASSUMPTION**). Listing `+1 872-529-5667` on the complaint and Claim Notice while refusing calls creates a minor risk that Capital One phones him, gets voicemail, and logs "attempted to contact consumer" without putting an offer in writing.
* **Why no strategy reversal is needed (one-line procedural addition only):** Written-only is Gustavo's explicit instruction (`case-file.md`) and creates an airtight evidentiary trail if this goes to §31.9 arbitration — the paper-trail benefit is worth the slight friction cost. **Concrete fix:** Add one sentence at the end of both complaints' narratives (or contact-preference notes): `"Please send all responses in writing by email to gustavo@aylons.com or by mail to the address above so I have a complete written record."`

---

## Missing Facts

The following facts are absent from `complaints-pack.md`, `case-file.md`, `claim-notice.md`, and `SPEC.md` and must be verified before filing:

1. **Return/cancellation status of the seven tracked purchases** (The Home Depot Aug 11 $50.00; Temu Aug 12 $14.64; five eBay orders Aug 31–Oct 30 totaling $62.92) — marked `UNKNOWN` in `SPEC.md`.
2. **Exact verbatim text of the operative Capital One Shopping Terms of Service** — especially §§2.2, 4.5, 6.8, **§17.1** (currently sourced only from `"secondary sources"` per `SPEC.md`), and §31.9 (including exact arbitration fee allocation and whether any household-account limit exists).
3. **Whether any Capital One Shopping session exited through Gustavo's FoxyProxy/VPS IP** (`SPEC.md`: `UNKNOWN`), and whether `felix-browser` (where the Shopping extension was installed Oct 28) shares that same VPS IP.
4. **Whether Gustavo installed or used the Capital One Shopping browser extension on his own desktop browser** (relevant to the `"app and website"` access claim).
5. **Exact verbatim contents of the assembled exhibits in `capital-one-complaint-attachment-packet-2026-11-25.pdf`:**
   * Whether `Exhibit A` contains complete, unedited confirmation emails (including pending/forfeiture disclaimers) or only a compiled table plus excerpted lines;
   * Whether `Exhibit E` (Britney's Nov 18 19:56 CT reply) actually invites a supplement;
   * Whether `Exhibit F` (the Nov 19 supplement sent as Gmail msg `1a1f58202669a428`) contains the superseded line `"nothing on that page told me which flow I was in"`;
   * Whether `Exhibit I` actually includes a frame showing `"Creating Account"` (not listed among the three stills described in `case-file.md`) and whether Gustavo independently recalls seeing `"Creating Account"` on Nov 17 vs. reconstructing it on Nov 25;
   * Exact wording of `Exhibit C` (Nov 18 termination notice) and `Exhibit G` (Amanda's Nov 21 denial, including the exact Terms paragraph quoted).
6. **True lifetime gift-card redemption history and true rewards balance** (whether any historical redemption occurred prior to his memory/Gmail search, and whether any earlier or post-Oct 30 rewards existed beyond the seven emails).
7. **Whether either flat $50.00 reward** (Aug 11 Home Depot; Oct 16 eBay) was a single-use promotional offer (`SPEC.md`: `UNKNOWN`).
8. **Hiển Anh's Capital One Shopping account exposure:** her current unredeemed rewards balance, whether her account shares the same residential IP, address, devices, or payment cards, and whether she has seen any verification flags.
9. **Actual current CFPB online complaint portal dropdown options:** whether `Capital One Shopping` / `Capital One Shopping Holdings, LLC` appears as a distinct company and what exact Product / Issue categories exist.
10. **Actual USPS Certified Mail delivery date** for article `9589 0710 5270 3699 9197 42` (estimated Nov 30, 2026; not yet delivered).
11. **Mail-routing integrity across `capitalone@aylons.com` → `gustavo@aylons.com.br`** (whether any filtering/routing issue could explain `"The link never arrived"` on Nov 17 or missing historical emails).

---

## Verdicts, Top Five Changes, and Capital One's Strongest Unanswered Argument

### (a) Verdict Per Complaint

* **CFPB Complaint (`complaints-pack.md` §1):** **EDIT FIRST** *(and hold filing until the pre-filing verification checklist, Hiển Anh's reward redemption, and USPS Claim Notice delivery scan are completed).*
* **Illinois AG Complaint — Long Version (verbatim CFPB narrative, `complaints-pack.md` §2):** **EDIT FIRST** *(inherits every narrative, evidentiary, and strategic defect of the CFPB text plus the stale `"Same five items"` attachment reference).*
* **Illinois AG Complaint — Short Description (`complaints-pack.md` §2, line 71):** **EDIT FIRST** *(omits `capitalone@aylons.com` from both form fields and description, drops Amanda's duplicate-account citation before abruptly raising `"duplicate-account flag"`, overstates provisional processing notices as `"rewards I had earned"`, asserts unprovable `"before any alleged violation"`, and retains the stale `"Same five items"` attachment reference).*

### (b) The Five Changes That Would Most Improve the Expected Outcome

1. **Clear the four hard pre-filing gates before submitting anything:** Audit all seven tracked orders for returns/cancellations; have Hiển Anh redeem any unredeemed rewards on her account first; read the verbatim operative Terms (§§2.2, 6.8, 17.1) and verify Exhibits A, E, F, and I; and wait at least for the USPS delivery scan (~Nov 30) — strongly considering a 10–14 day pause post-delivery (or filing Illinois AG first) so Legal can evaluate a cheap $127.56 Claim Notice settlement before front-line CFPB compliance locks in a refusal.
2. **Fix the CFPB product/entity framing:** Stop treating a `Capital One Shopping Holdings, LLC` portal closure as a closed `"Checking or savings account"`; verify actual CFPB portal dropdowns, explicitly name the LLC in sentence 1, clarify immediately that Capital One bank accounts remain open and unaffected, and prioritize the Illinois AG if the CFPB portal has no accurate category.
3. **Delete the affirmative-facts paragraph (`line 37`) and the unverified §17.1 closing argument (`line 39`):** Eliminate every unprompted, falsifiable representation (uncertain `"never redeemed"`, VPN/extension-exposed `"accessed it only through..."`, household spotlight, subjective resale intent) and replace the unverified `"not prohibited by law"` lecture with a tight consumer-protection close focused on unexplained forfeiture of accrued rewards and refusal to provide an itemized balance.
4. **Eliminate the Exhibit F / Exhibit I / Nov 17 self-impeachment:** Remove `"could only be the product..."`, stop claiming the Nov 19 supplement contained `"the facts above"`, restore `"genuinely confused"` to match the mailed Claim Notice, add the Nov 17 failed OAuth sign-in step, verify Britney's `"invitation"`, and pull Exhibit I (post-termination Nov 25 stills reading `"you need to create an account"`) unless its contradictory copy is confronted head-on.
5. **Itemize the seven rewards honestly and rewrite `"Fair resolution"` in plain, realistic portal language:** List all seven dates, merchants, and amounts (highlighting that **$64.64** from Aug 11–12 had already passed the 90-day waiting period by Nov 18, while honestly disclosing the pending status of the October orders), remove the unexplained `"not less than $127.56"` and `"before any alleged violation"` claims, fix the broken `6`/`5`/`9`-exhibit lists, and add `capitalone@aylons.com` plus `ref. 91450G-YYEEJ` everywhere needed.

### (c) The Single Strongest Argument Capital One Has That the Complaints Do Not Currently Answer

Capital One does not need to prove fraud, prove subjective intent to resell, or prove that Gustavo intentionally opened a second account on November 17 — because under Sections 2.2 and 6.8 of the Terms of Service, Capital One Shopping reserves the right to cancel an account at any time without notice and forfeit all pending and earned rewards whenever it determines **in its sole discretion** that account activity is "suspicious" or "otherwise inconsistent" with its Terms, without any contractual obligation to issue findings of fact or disclose proprietary fraud-detection triggers (**ASSUMPTION:** standard non-disclosure of internal risk controls). Against that sole-discretion standard, Gustavo's real account footprint contains multiple objective §6.8 risk indicators that the complaints never confront or neutralize — a VPS/FoxyProxy browsing exit matching `"VPN"`, two active accounts at the same household address with overlapping Temu activity matching `"multiple or duplicate accounts"`, a per-service domain alias (`capitalone@aylons.com` routed to `.com.br`) resembling `"email relay services"`, dual OAuth and magic-link logins preceding an October 14 `"Account verification issue / Bank Linking"` flag, repeat electronics multiples on eBay matching `"activity resembling reseller behavior"`, an unverified history of frequent returns matching `"a pattern of returning products"`, and provisional `"processing"` rewards mostly still inside a 30–90 day validation window — leaving Capital One able to stand squarely on its written contract, point out that the complainant's own §17.1 citation confirms its broad termination authority while alleging no unlawful motive, and close the regulatory inquiry without ever litigating what happened on November 17.
