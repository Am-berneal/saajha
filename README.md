<p align="center">
  <img src="assets/logo/saajha-app-icon.png" alt="Saajha logo" width="96">
</p>

<h1 align="center">Saajha · साझा</h1>

<p align="center">
  <b>An agentic, voice-first compliance munshi for India's micro enterprises.</b><br>
  The buyer funds it. The supplier just speaks. Every invoice is filed, confirmed and paid on time.
</p>

<p align="center">
  <img alt="Hackathon" src="https://img.shields.io/badge/Tech4Bharat-2026-0F4C5C">
  <img alt="Theme" src="https://img.shields.io/badge/Theme%203-MSME%20Finance%20%26%20Compliance-F2A541">
  <img alt="Problem statement" src="https://img.shields.io/badge/PS%203.1-Compliance%20paperwork-1A6A7E">
  <img alt="AI type" src="https://img.shields.io/badge/AI-Agentic-2E7D32">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-lightgrey">
</p>

<p align="center">
  <a href="#run-the-prototype"><b>Run the prototype</b></a> ·
  <a href="docs/IDEA.md">Idea brief</a> ·
  <a href="docs/ARCHITECTURE.md">Agent architecture</a> ·
  <a href="docs/FIELD-RESEARCH.md">Field research</a> ·
  <a href="docs/DEMO-SCRIPT.md">Demo script</a> ·
  <a href="#proof-not-claims-check-it-yourself">Proof</a> ·
  <a href="#course-corrections-said-publicly">Course corrections</a>
</p>

---

## Built for Tech4Bharat 2026

**Tech4Bharat 2026**, the national student hackathon of the Global Accelerators Vision Summit (Karnataka Arya Vysya Mahasabha × JanAI × RV College of Engineering). Grand Finale: 27 December 2026, Bangalore Palace, Bengaluru.

**Theme 3: MSME Finance & Compliance → Problem statement 3.1: Compliance paperwork.**
Micro enterprises lose time and profit to compliance paperwork.

### How Saajha meets the Tech4Bharat requirements

| Requirement | How Saajha meets it | Where to see it |
|---|---|---|
| **Voice-first, vernacular** for low-literacy users on entry-level Android with unreliable connectivity | Bills spoken in Hindi on WhatsApp; every screen has "Read aloud"; missed-call IVR + SMS for keypad phones | *Speak a bill*, *Feature phone* |
| **Agentic AI:** plans across steps, keeps case memory, recovers from failures | The **Munshi agent** plans each case, remembers buyer habits, and falls back WhatsApp → SMS → voice call when a channel fails | *Agent: memory & recovery* |
| **Human approval** before money, legal or personal-data actions | Buyer confirms delivery; owner approves legal reminders; owner signs with DSC; CA approves filings; consent before any bank data | *Agent*, *JanAI Café*, *CA cockpit*, *Get paid today* |
| **Assisted path via JanAI Café** where documents, authentication or presence are needed | Agent routes DSC signing, Udyam updates, GST registration and KYC to the nearest JanAI Café operator | *JanAI Café console* |
| **Explicit consent, minimum data** | Voice-read consent; bank data off by default; never takes contacts, location, gallery or Aadhaar number | *Consent (first use)* |
| **Mock integrations disclosed and labelled** | Every simulated GSTN, GSP, TReDS and portal step carries a dashed **SIMULATED** tag; *System status* lists what is real and what is simulated | All screens, *System status* |
| **Working prototype, measurable AI quality** | Real backend: Gemini extraction with schema validation and fallbacks, rules engine, signed ledger, agent loop, 41 tests (8 known failures kept on purpose), labelled evaluation with a hold-out set | *System status*, *AI monitoring*, *Tamper test* |
| **Field research first** | Interview plan with owners, buyers, CAs and café operators | [docs/FIELD-RESEARCH.md](docs/FIELD-RESEARCH.md) |
| **Entrepreneurial: market, model, scale, job creation** | Buyer-paid subscription; Saajha Sathi jobs (~1 per 150 businesses); CAs serve more clients | *Landing → Jobs it creates*, *JanAI Café* |

## The problem, in users' own words

We started from complaints, not from a model. Field interviews have **not started yet** ([plan](docs/FIELD-RESEARCH.md)), so every line below comes from public reports, industry bodies and news, linked under [Sources](#sources). Nothing here is our own survey.

| Who is complaining | What they say (paraphrased) | Number |
|---|---|---|
| **Recordent, Indian SME Receivables Report 2026** (data from ~1.1 lakh MSMEs, 1M+ transactions) | Small firms already give short credit; the delay comes from buyers' payment discipline, not long credit terms | **73 days** average invoice-to-cash vs the **45-day** legal limit · **82.6%** of invoices on 0–30 day terms · ~**₹3.83 crore** per firm overdue for 360+ days |
| **Economic Survey 2025-26** | Owners hesitate to take the legal route because they fear losing the buyer | **₹8.1 lakh crore** locked in delayed payments |
| **India SME Forum**, on the GST Invoice Management System (IMS) | A narrow monthly window, credit notes that must be accepted or rejected at once, a 500-document download cap and no bulk or offline tools; owners on basic accounting software are hit hardest | ~**₹1.5 lakh a year** extra compliance cost (ISF's own estimate) |
| **FISME**, on IMS | IMS is not truly optional for a small supplier: if the buyer rejects an invoice, the supplier's compliance is hit even if the supplier never opened IMS | — |
| **MSE owners and associations**, on the 45-day rule (Sec 43B(h), now Sec 37(2)(g)) | Some buyers cancelled orders or shifted to unregistered suppliers; textile and dyeing units reported cancellations | — |
| **Small traders**, on GST notices | Automated notices ask for documents the government already holds; UPI-data notices in Karnataka pushed some vendors back to cash, and SBI Research warned about exactly that | ~**6,000** UPI-based notices in Karnataka |

### One workflow, before and after

*Illustrative owner, not an interviewed person:* a kurta maker with six workers who sells to three traders.

| Step | Today | With Saajha | Status |
|---|---|---|---|
| **Make the bill** | Written by hand, typed up at night or by the CA from photos; GST rate mistakes | Speaks the bill in Hindi; a draft GST invoice is computed by cited rules code; owner confirms | Real code |
| **Prove delivery** | No written acceptance; later disputes over *when* goods arrived | Buyer taps **Goods received**; both sides sign; the date goes into a hash-chained ledger | Real code |
| **Know when money is due** | Nobody tracks it; the 45-day clock is invisible | Due date, days left and statutory interest computed from the signed acceptance date (MSMED Sec 15–16) | Real code |
| **Chase payment** | Awkward phone calls; legal route avoided to protect the relationship | The Munshi agent sends polite reminders, switches channel when one fails, and asks the owner before any interest or legal step | Agent real, delivery simulated |
| **Buyer's IMS action** | Buyer rejects in IMS; supplier finds out at filing time | Purchase-side pre-matching with accept / pending / reject suggestions | Matcher real, GSTN data simulated |
| **Monthly filing** | CA chases bills; late fees | GSTR-1 drafted from the ledger; CA approves in a batch | Draft real, filing simulated |
| **A notice arrives** | Legal English the owner cannot read; panic | Notice explained in Hindi and read aloud | Real in live mode (Gemini) |
| **Count the cost** | Invisible | Monthly **Compliance Loss Statement**: hours and rupees lost to paperwork | Prototype screen |

## The insight

Since **1 April 2026**, the micro supplier's compliance is the **buyer's** money problem too:

- **IMS is mandatory**; a buyer's ITC cannot exceed GSTR-2B, built from the *supplier's* GSTR-1 (CGST Sec 16(2)(aa)). A supplier who files late blocks the buyer's credit.
- **Income-tax Act 2025, Sec 37(2)(g)** (formerly 43B(h)): a buyer who pays a micro or small supplier after 15/45 days loses the deduction.
- **MSMED Act Sec 15–16**: late payment carries compound interest at 3× the RBI bank rate.

So Saajha flips who pays: **the buyer sponsors its micro suppliers' compliance**; the supplier pays nothing.

## How it works

1. **Consent.** Read aloud in Hindi; only the data filing needs.
2. **Speak the bill.** A WhatsApp voice note (or bill photo) becomes a GST invoice.
3. **Buyer taps "Goods received".** The acceptance date is signed by both sides, starting the 45-day clock.
4. **The Munshi agent takes over the case.** It remembers, follows up, recovers from failed channels, and asks the owner before any legal or money step.
5. **Filed and matched.** GSTR-1 drafted, buyer's IMS pre-matched, CA approves in a batch.
6. **Assisted path.** Anything needing a signature or document goes to a JanAI Café, done with the owner.
7. **Paid on time**, or cash today against the confirmed invoice (TReDS / ULI; also touches Theme 3.2).

Every month the owner gets a **Compliance Loss Statement**: what paperwork cost in hours and rupees.

## What makes it different

| | Saajha | Billing / GST apps | Payment-recovery apps |
|---|---|---|---|
| Who pays | Buyer | Supplier | Supplier |
| Acceptance date signed by both at delivery | ✅ | ❌ | ❌ |
| Agent with case memory and channel fallback | ✅ | ❌ | Partly |
| Purchase-side IMS triage | ✅ | Partly | ❌ |
| Time and money loss measured monthly | ✅ | ❌ | ❌ |
| Law as versioned, cited rules code | ✅ | ❌ | ❌ |
| Works on a keypad phone and via JanAI Café | ✅ | ❌ | ❌ |
| Creates local jobs (Saajha Sathi) | ✅ | ❌ | ❌ |

### Unique features

Built around the 2026 rules (mandatory IMS, the 45-day rule), not around a generic billing app:

| Feature | Why it matters | Status |
|---|---|---|
| **Two-party signed acceptance** | The 45-day clock starts from a date both sides signed, so "when did goods arrive?" stops being an argument | Real code (Ed25519 + hash chain) |
| **Tamper test anyone can run** | Change one rupee in a signed invoice and verification fails, on screen and in a test | Real code |
| **Law as versioned, cited code** | Every rupee, date and deadline carries a rule ID, legal citation and ruleset version; the AI never computes money | Real code |
| **Asks instead of guessing** | A missing rate or quantity becomes a question to the owner, not a made-up number | Real code + test |
| **Approval gate on the agent** | No reminder with interest, no legal step and no data sharing without the owner's tap; a rejected step is never sent | Real code + test |
| **Buyer-paid model** | The buyer has its own reason to pay (ITC from the supplier's GSTR-1; deduction under Sec 37(2)(g)) | Unvalidated, see [Course corrections](#course-corrections-said-publicly) |
| **Keypad phone + JanAI Café path** | Missed call and SMS for owners without a smartphone; an operator helps with DSC, KYC and registration | Prototype screens (simulated) |

**Next, not built yet** (listed so nobody mistakes them for features):

- **Deduction-loss alert for the buyer:** on day 40, tell the buyer's accountant which invoices lose their Sec 37(2)(g) deduction in 5 days.
- **IMS rejection explainer for the supplier:** when a buyer rejects an invoice, tell the owner in Hindi what was rejected and what to fix.
- **One-tap delayed-payment case:** draft an MSME ODR / Samadhaan application from the signed ledger, sent only after the owner approves.

## Screenshots

| Landing | Speak a bill | Buyer confirms (2 phones) |
|---|---|---|
| ![Landing](assets/screenshots/01-landing.png) | ![Speak a bill](assets/screenshots/02-speak-a-bill.png) | ![Handshake](assets/screenshots/03-handshake.png) |

| Bill from photo | Tamper test | AI monitoring |
|---|---|---|
| ![Bill from photo](assets/screenshots/10-bill-photo.png) | ![Tamper test](assets/screenshots/11-tamper-test.png) | ![AI monitoring](assets/screenshots/12-ai-monitoring.png) |

| Agent: memory & recovery | JanAI Café console | Consent |
|---|---|---|
| ![Agent](assets/screenshots/07-agent.png) | ![JanAI Café](assets/screenshots/08-janai-cafe.png) | ![Consent](assets/screenshots/09-consent.png) |

| Compliance Loss Statement | Buyer dashboard | CA cockpit |
|---|---|---|
| ![Loss statement](assets/screenshots/04-loss-statement.png) | ![Buyer dashboard](assets/screenshots/05-buyer-dashboard.png) | ![CA cockpit](assets/screenshots/06-ca-cockpit.png) |

## Run the prototype

There are two ways. Both use the same `index.html`.

### 1. Demo mode (no install)

Open `index.html` in Chrome, Edge or Firefox, or use the live page: https://am-berneal.github.io/saajha/
Animated walkthrough with sample data. The header says **DEMO mode**.

### 2. Live mode (real backend + Gemini) — recommended for judging

Needs Python 3.10+ and a free Gemini key from https://aistudio.google.com/apikey

**Windows (PowerShell), one line at a time:**

```powershell
cd saajha\backend
copy .env.example .env
notepad .env
.\run.bat
```

Paste your key after `GEMINI_API_KEY=` in Notepad and save. `run.bat` creates a virtual environment, installs packages, runs the tests and the baseline evaluation, then starts the server. Open **http://localhost:8000**. The header turns green: **LIVE · backend connected · Gemini on**.

**macOS / Linux:** `cd saajha/backend && cp .env.example .env && ./run.sh`

No key? Live mode still works: the backend falls back to the browser's Hindi speech recognition plus a rule-based Hindi/Hinglish parser, and says so on screen.

| Action | How |
|---|---|
| Guided demo with captions | **Play guided demo** (top right) |
| Play / pause | `Space` |
| Previous / next screen | `←` / `→` |
| Jump to any screen | Left menu |

**What is live** (green **LIVE** panels): *Speak a bill* (record or type in Hindi/Hinglish), *Bill from photo* (camera or the sample handwritten bill), *Agent* (real plan → fail → recover → approval loop), *Notice decoder* (photo or text), *Tamper test*, *Proof verification*, *System status*, *AI monitoring*.

## Screens (24)

| Group | Screens |
|---|---|
| Story | Landing page |
| Supplier app (phone) | Consent · Home · Speak a bill · **Bill from photo** · Buyer confirms (2 phones) · Invoice & pay-by clock · Agent: memory & recovery · Overdue recovery · Get paid today · Purchase bills (IMS) · Compliance Loss Statement · Notice decoder |
| Assisted path & jobs | JanAI Café console · **Saajha Sathi app** |
| Buyer (web) | Invite suppliers · Buyer dashboard |
| CA & admin (web) | CA cockpit · Regulation watcher |
| System & AI (web) | **System status** · **AI monitoring & accuracy** |
| Trust & reach | Proof verification · **Tamper test** · Feature phone (missed call) |

## Tech

**Frontend:** one self-contained `index.html` (HTML, CSS, vanilla JS). Detects the backend at load and switches to live mode.

**Backend (`backend/`, working code):**

| Part | What it does | File |
|---|---|---|
| API | FastAPI, serves the prototype and `/api/*` on one port | `app.py` |
| AI layer | Google Gemini (audio, image, text) → strict JSON schema validated with pydantic → 1 retry → fallback. Every call logged. | `saajha_core/ai.py` |
| Offline parser | Rule-based Hindi/Hinglish bill parser (number words like *saadhe teen sau*, Devanagari digits, buyer aliases) | `saajha_core/numparse.py` |
| Rules engine | GST rates, place of supply, MSMED Sec 15/16 due date and interest, GSTR deadlines and late fees. Every result carries rule ID, citation and ruleset version. | `saajha_core/rules.py` |
| Signed ledger | SHA-256 hash chain, Ed25519 signatures per party, verify and tamper test | `saajha_core/ledger.py` |
| Munshi agent | Plan → tools → per-case memory → channel fallback (WhatsApp → SMS → voice → JanAI Café) → approval gate | `saajha_core/agent.py` |
| IMS matcher | Purchase-bill matching with accept / pending / reject suggestions | `saajha_core/ims.py` |
| Evaluation | Labelled Hindi/Hinglish test set + hold-out set, scoring script | `eval/` |
| Tests | 41 pytest tests (33 pass, 8 known failures kept as `xfail`): rules, parser, ledger tamper detection, agent recovery and approval gate, mocked Gemini retry/fallback, API | `tests/` |

### Measured, not claimed

| Engine | Dev set (60) | Hold-out (20) | Money total right | Silent errors |
|---|---|---|---|---|
| Rule parser (no AI), measured 2026-11-15 | 100% | **60%** | 90% | 6 |
| Gemini | **Not measured yet:** the only attempted run fell back to the rule parser on 80/80 sentences. A number will be published only from a run with 0 fallbacks. | | | |

Both sets are **synthetic** utterances written by the team, not field data. The hold-out set was written after the parser was frozen. The parser is perfect on what it was built for and weak on new phrasing, which is exactly why the AI layer exists. The app's *AI monitoring* screen reads these numbers from the evaluation output; nothing is typed in.

> **Design principle:** the AI reads and talks. Every rupee, date and deadline is computed by deterministic rules code with a citation, and a human approves every money, legal or personal-data action.

**Planned production additions:** WhatsApp Cloud API, Bhashini / AI4Bharat speech for more languages, GSP for GSTR-1/IFF and IMS, Account Aggregator, TReDS.

## Proof, not claims: check it yourself

Every claim above maps to a test you can run in about two minutes (Windows: `run.bat` does the same).

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q           # expected: 33 passed, 8 xfailed
python eval/run_eval.py --engine rules
```

| Claim | Proved by |
|---|---|
| Changing a signed invoice is detected | `tests/test_ledger.py::test_chain_and_tamper_detection` |
| Signatures are Ed25519 and verify | `tests/test_ledger.py::test_signatures_are_ed25519_and_verify` |
| Payment due date never exceeds 45 days | `tests/test_rules.py::test_msmed_due_date_caps_at_45` |
| Interest is 3× bank rate, compounded monthly | `tests/test_rules.py::test_interest_three_times_bank_rate_monthly_compound` |
| Every rules result carries a citation | `tests/test_rules.py::test_every_result_has_citation` |
| The agent recovers from a failed channel and waits for approval | `tests/test_agent.py::test_agent_recovers_from_channel_failure_and_waits_for_approval` |
| A reminder the owner rejects is never sent | `tests/test_agent.py::test_agent_reject_keeps_reminder_unsent` |
| Missing rate → a question, not a guess | `tests/test_parser.py::test_missing_rate_asks_instead_of_guessing` |
| Bad AI output → retry → safe fallback | `tests/test_ai_mocked.py` (4 tests, Gemini mocked) |
| What the parser still gets wrong | `tests/test_known_failures.py` (below) |

### Known failures, kept on purpose

All 20 hold-out sentences run as tests. The 8 the rule parser gets wrong are marked `xfail(strict=True)`: they document today's limits, and if a fix makes one pass, pytest fails until this list is updated.

| ID | Sentence | What goes wrong |
|---|---|---|
| H003 | *jain ji ko ek darjan shirt 500 wali* | "one dozen" read as 1, not 12 |
| H004 | *bansal ko 2 peti dabbe, ek peti mein 50, 20 rupaye ka ek* | packs × per-pack not multiplied |
| H005 | *sharma ji ko kurta 50 piece rate four hundred* | English number words not read (asks a question instead) |
| H009 | *gupta ji ko 50 kurta 400 wale minus 5 return* | returns not subtracted |
| H010 | *sharma ji ko poune do sau ke 30 dupatte* | "poune do sau" (175) read as 200 |
| H011 | *बंसल जी को सवा सौ डिब्बे बीस के* | "sava sau" (125) read as 100 |
| H013 | *gupta retail 20 saree 800 aur sharma ji 10 kurta 400* | two buyers in one sentence merged |
| H017 | *gupta ji ko bees saree aur bees dupatte, saree 900 dupatta 250* | rates listed after items mis-paired (asks a question) |

6 of these 8 are **silent errors**: a wrong number with no question asked. That is why every draft is shown to the owner before it is issued, and why the AI layer exists.

## Simulated integrations (disclosed)

| Integration | Status in prototype |
|---|---|
| GSTN / GSP: GSTR-1 filing, IMS data, notice data | Simulated |
| TReDS / lender offer | Simulated |
| Account Aggregator consent flow | Simulated |
| GST portal submission from JanAI Café | Simulated |
| WhatsApp / SMS / voice-call delivery used by the agent | Simulated (agent logic is real) |
| Speech recognition, invoice extraction, notice reading | **Real** in live mode (Gemini), animated in demo mode |
| Ledger, signatures, tamper test, rules engine, agent, IMS matching | **Real code** |
| Rule-watcher notification, buyer and CA dashboards | Sample data |

All names, GSTINs, amounts and notices are **fictional sample data**.

## Repository structure

```
saajha/
├── index.html                # the prototype (24 screens, demo + live mode)
├── assets/
│   ├── logo/                 # app icon, symbols, favicon
│   ├── samples/              # sample handwritten bill photo
│   └── screenshots/
├── backend/
│   ├── app.py                # FastAPI server (serves index.html + /api)
│   ├── saajha_core/          # ai, rules, ledger, agent, ims, parser, db
│   ├── eval/                 # dataset.jsonl, holdout.jsonl, run_eval.py
│   ├── tests/                # pytest suite
│   ├── samples/              # sample bill for the API
│   ├── requirements.txt
│   ├── .env.example          # GEMINI_API_KEY, GEMINI_MODEL
│   ├── run.bat / run.sh
│   └── README.md
├── docs/                     # IDEA, ARCHITECTURE, FIELD-RESEARCH, DEMO-SCRIPT
├── LICENSE
└── README.md
```

## Course corrections (said publicly)

This entry was **not shortlisted** for the Tech4Bharat 2026 finale. Below is what we got wrong or have not proved, stated here instead of hidden:

1. **We removed numbers we had not measured.** Earlier pitch drafts had an owner survey, hours saved, rupees saved and a Gemini accuracy figure. None were measured, so all were taken out. Every number in this README is either from a linked public source or from a file this repo generates.
2. **Field research has not started.** [docs/FIELD-RESEARCH.md](docs/FIELD-RESEARCH.md) is a plan, not findings. The problem section uses public reports until we have our own interviews.
3. **The rule parser looked perfect and wasn't.** 100% on the set it was built on, 60% on sentences written afterwards. We now report both, and the failures are tests.
4. **Gemini has not been measured yet.** The one attempted run fell back to the rule parser on all 80 sentences (an API-key problem), so its numbers were the parser's, not Gemini's. We will publish a Gemini number only from a run with zero fallbacks.
5. **Overlap with existing work.** Billing apps (Vyapar, myBillBook, Khatabook) already make GST invoices; TReDS already discounts accepted invoices; the MSME ODR / Samadhaan portal already handles delayed-payment cases; GSTN's own IMS already does accept/reject. Saajha should not rebuild these. Its only new part is the link between them: a signed acceptance date that drives the 45-day clock, the reminders, the filing and the evidence. Where an existing tool does a step, Saajha should hand off to it.
6. **The buyer-pays model is our biggest unproven bet.** If buyers will not pay, the fallbacks are a CA-paid or trade-association-paid plan. Buyer interviews come first in the field plan for this reason.
7. **The 45-day rule has a known side effect** (some buyers avoid registered micro suppliers). Saajha makes paying on time easier for a willing buyer; it cannot stop a buyer who chooses to switch suppliers.
8. **The brief asked for a team of four; this was built by one person.** Scope was cut to what one person could build and test; everything simulated is labelled.

## Team 

| Name | College | Role |
|---|---|---|
| Amberneal Singh | Thapar University | Full Stack Developer |

## Sources

- Recordent, *Indian SME Receivables Report 2026*: [Telangana Today](https://telanganatoday.com/indian-msmes-face-mounting-delayed-payments-recordent-report-reveals) · [KNN India](https://knnindia.co.in/news/newsdetails/msme/delayed-payments-stretch-msme-cash-cycles-strain-working-capital-report)
- Economic Survey 2025-26 on delayed payments: [The Week / PTI](https://www.theweek.in/wire-updates/business/2026/01/29/survey-flags-delayed-payment-challenge-for-msmes-suggests-expansion-of-cash-flow-based-lending.html) · [KNN India](https://knnindia.co.in/news/newsdetails/msme/economic-survey-flags-delayed-payments-lack-of-access-to-formal-credit-as-key-challenges-for-msmes)
- India SME Forum on IMS cost: [ThePrint / ANI](https://theprint.in/ani-press-releases/msmes-cannot-afford-additional-rs-1-5-lakhs-per-year-as-cost-of-compliance-due-to-ims-india-sme-forum/2574836)
- FISME on IMS: [PR Newswire](https://www.prnewswire.com/in/news-releases/msmes-facing-ims-challenge-fisme-302357112.html)
- 45-day rule and order cancellations: [Business Today](https://www.businesstoday.in/india/story/i-t-clause-to-ensure-msmes-are-paid-on-time-causing-loss-of-business-report-428395-2024-05-06) · [The Hindu via PressReader](https://www.pressreader.com/india/the-hindu-erode-9WW6/20240331/283283167688647) · [Taxscan, Rajya Sabha discussion](https://www.taxscan.in/other-taxations/rajya-sabha-notes-impact-of-section-43bh-of-finance-act-2023-on-msme-payments-and-buyer-evasion-read-order-1449331) · [Punjab Dyers Association via AlchemPro](https://www.alchempro.com/news/textile-news/indian-textile-industry-faces-order-cancellations-due-to-payment-rule-293907-newsdetails.htm)
- GST notices and compliance burden: [ThePrint opinion](https://theprint.in/opinion/how-gst-is-killing-small-businesses-with-inspector-raj-and-suffocating-compliance/861816) · [Business Today on UPI notices](https://www.businesstoday.in/india/story/hunting-small-guys-letting-off-ipl-dudes-startup-founder-slams-gst-notices-over-upi-485937-2025-07-23) · [KNN India on SBI Research](https://knnindia.co.in/news/newsdetails/economy/aggressive-tax-enforcement-may-undermine-gst-formalisation-gains-sbi)

## Disclaimer

Saajha is a hackathon prototype. Legal references (CGST Act, MSMED Act, Income-tax Act 2025) are summarised for illustration and are not legal or tax advice. Verify with a Chartered Accountant before relying on any figure.

## License

[MIT](LICENSE)
