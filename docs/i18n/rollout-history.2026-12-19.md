# Archived rollout ledger

This is the working ledger preserved before the final consolidation on 19 December 2026. It intentionally retains interim and superseded statuses. Use [the root PLAN.md](../../PLAN.md) and the current review registries for release decisions.

---

# Repository completion ledger

Last updated: 19 December 2026

This ledger records work that belongs to this documentation repository. The
technical localization workflow and commands live in the
[documentation localization guide](docs/i18n/README.md).

## Completed locally: production documentation alignment

The supporting Markdown-only corrections and all 16 sequential documentation
revisions are complete locally. Each language finished its complete
build/browser checkpoint before the next began. The owner authorized signed
commits and pushes on 19 December 2026. Supporting commits are pushed;
production deployment and App-link verification remain external handoffs.
The White Paper publication rollout below remains paused.

Evidence and all 40 English participant routes are inventoried in
[PRODUCTION_ALIGNMENT_AUDIT.md](PRODUCTION_ALIGNMENT_AUDIT.md). Changes outside
the websites are tracked in [PRODUCTION_FOLLOWUPS.md](PRODUCTION_FOLLOWUPS.md).
The newly authorized supporting-repository changes are Markdown only.

Verified production refs on 19 December 2026:

- App `master`: `a0d24a870cd16dd1f2601453fe503baa1e98d57d`.
- Core `master`: `3544fcbcc44211633e24d60510994beca9afbdac`.
- Protocol v1.1.0: `ce090fd3d5a7493c726fb939da39af15ef1c9d7c`.

The owner confirmed the current features are live. Source history, current
handlers/forms, authorization and tests supply the evidence; individual Pool
configuration and external operational compliance are not independently
certified. Existing App/Core checkouts and staged App work remain untouched.

### English implementation checkpoint

- [x] Compare earlier production histories with current behavior and each old
  documentation baseline, including reversals/restored regional features.
- [x] Correct seven participant guides: credit limits/direct contributions,
  accounts, values/prices, public profiles, holders, governance and lifecycle.
- [x] Prepare factual Privacy Notice v1.1; preserve legal positions and Terms.
- [x] Add three software reference guides, exact current upstream OpenAPI and
  explicit schema omissions; correct contract/routing/event explanations.
- [x] Preserve all published White Paper sources/TeX/PDFs, other legal texts,
  splash catalogs, media, and training scripts. Add web-only current context.
- [x] Pin earlier translated files and their true review sources; show a
  marked English-update notice without claiming translation completion.
- [x] Complete actual-tree builds, focused checks and browser review.
- [x] User accepted the English checkpoint on 19 December 2026 by requesting
  final checks, commit, and push of both repositories. Sequential translation
  checkpoints are recorded below.
- [ ] Verify production deployment after software-docs `main` and docs
  `master` are pushed in that order.

Privacy v1.1 is prepared with publication/effective date 19 December 2026. If
production deployment occurs later, move those dates together and re-review
its source hash. The other three policies remain v1.0 and Terms remains v1.1.
No deployment or new legal approval is asserted by this preparation.

### Supporting repository documentation checkpoint

- [x] Protocol: clarify incoming-swap thresholds, direct receipts and event
  scope in `docs/SPEC.md`; link the maintained software reference from README.
- [x] Core: clarify API-reference omissions, `deposit_cap`, and derived
  activity classification in `docs/API.md`.
- [x] ETH Tracker: clarify `LIMIT_SET`, checked `POOL_DEPOSIT` and swap events
  in `docs/NATS.md`.
- [x] ETH Indexer: clarify overlapping raw events, direct receipts, inventory
  reconciliation and output-denominated Pool fees in `DATA_GUIDE.md`.
- [x] Simulator: distinguish rolling-window research controls from deployed
  balance-based credit limits in README and record this in its plan.
- [x] Verify all five worktrees change only `.md` files and pass
  `git diff --check`. No App/Core runtime source, Solidity, ABI, generated
  schemas, migrations, tests, model rules or frozen results were changed.
- [x] Signed Markdown-only commits pushed to the five existing upstream branches;
  remote commit IDs verified and recorded in the checkpoint below.

Exact checkout commits and changed paths are recorded in
[PRODUCTION_DOCS_FOLLOWUP_CHECKPOINT.json](PRODUCTION_DOCS_FOLLOWUP_CHECKPOINT.json).
The missing local ETH Indexer checkout was created at its current GitHub head;
the other existing checkouts and their branches were preserved.

### Sequential production revision translations

Existing translations remain published against their recorded previous sources;
this table concerns only the new production corrections and Privacy revision.
The technical guide is [docs/i18n/README.md](docs/i18n/README.md). Existing
White Paper translation/PDF progress below is a separate paused project.

| Order | Locale | Seven guide revisions | Privacy v1.1 | Review / release |
| ---: | --- | --- | --- | --- |
| — | English (`en`) | Accepted; pushed | Accepted; pushed | Deployment verification pending |
| 1 | French (`fr`) | Complete | Complete | Build and 56 browser scenarios passed; deployment pending |
| 2 | Spanish (`es`) | Complete | Complete | Build and 56 browser scenarios passed; deployment pending |
| 3 | Portuguese (`pt`) | Complete | Complete | Build and 56 browser scenarios passed; deployment pending |
| 4 | Italian (`it`) | Complete | Complete | Build, 32 locale browser scenarios and 20 software destinations passed; deployment pending |
| 5 | Kiswahili (`sw`) | Complete | Complete | Build, 32 locale browser scenarios and 20 software destinations passed; deployment pending |
| 6 | German (`de`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and mobile-table regression passed; deployment pending |
| 7 | Ukrainian (`uk`) | Complete | Complete | Build, 32 locale browser scenarios and 20 software destinations passed; deployment pending |
| 8 | Serbian (`sr`) | Complete | Complete | Build, 32 locale browser scenarios and 20 software destinations passed; deployment pending |
| 9 | Arabic (`ar`) | Complete | Complete | Build, 32 RTL locale browser scenarios, 20 software destinations and mobile-table regression passed; deployment pending |
| 10 | Dzongkha (`dz`) | Complete | Complete; full translation repaired | Build, 32 locale browser scenarios, 20 software destinations and mobile-table regression passed; deployment pending |
| 11 | Dutch (`nl`) | Complete | Complete | Build, 32 locale browser scenarios and 20 software destinations passed; deployment pending |
| 12 | Hindi (`hi`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and narrow-table checks passed; deployment pending |
| 13 | Simplified Chinese (`zh`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and narrow-table checks passed; deployment pending |
| 14 | Traditional Chinese (`zh-Hant`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and narrow-table checks passed; deployment pending |
| 15 | Filipino (`fil`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and narrow-table checks passed; deployment pending |
| 16 | Flemish (`nl-BE`) | Complete | Complete | Build, 32 locale browser scenarios, 20 software destinations and narrow-table checks passed; deployment pending |

All 16 locale checkpoints include semantic reconciliation, clarity revision,
independent back-translation, direct factual/legal meaning review, heading/link
checks and a complete build/browser pass. The 128 localized revised pages cover
1,103 reviewed changed units; all earlier translations are retained as exact
snapshots. No current production revision remains pending. The App and docs
registries match all 17 languages in display order.

Git handoff: owner-authorized signed commit/push on 19 December 2026.
Remaining external verification: [ ] production deployment;
[ ] deployed App-link verification. The promotion gate checks every reviewed
line, exact source/target predecessors and the locale manifest. Per-locale
`production-review.*.json` files retain the validation evidence.

### Current validation record

French production revision: all eight routes and 54 changed units reconciled,
independently back-translated and directly reviewed. Exact earlier translations
are preserved. The complete Node 22.23.4/npm 10.9.9 build passed 697 routes,
192 legacy anchors, localized indexes and the Cloudflare asset-size guard.
The browser checkpoint passed 56 scenarios: all eight French routes plus
software destinations at mobile/desktop widths in both themes. The French
query `facultatifs` returned only French results; language/theme settings
persisted. Privacy tables, the controlling-English link and localized heading
links passed. Mobile light and desktop dark screenshots were inspected.
Spanish then completed the same eight-route, 54-unit revision. Its complete
697-route build and 56 browser scenarios passed, including `opcionales`
search isolation, all four Privacy tables, mobile table scrolling and keyboard
navigation to the controlling English source without overwriting the saved
locale. The added table/source-link checks also passed for French.

Portuguese completed the same eight-route, 54-unit revision, with a passing
697-route build and 56 browser scenarios. The `opcionais` search remains
locale-isolated; four Privacy tables, mobile scrolling, keyboard English-source
navigation, heading links and persisted theme/language choices passed. Mobile
light and desktop dark screenshots were inspected.

Italian completed the eight-route, 54-unit revision. Its complete 697-route
build passed, followed by 32 locale browser scenarios and all 20 emitted
software-reference destinations/anchors. The `facoltativi` search, Privacy
tables, English-source keyboard visits, heading links, responsive layout and
theme/language persistence passed. Mobile light and desktop dark screenshots
were inspected.

Kiswahili completed the eight-route, 54-unit revision. Its complete 697-route
build, 32 locale browser scenarios and 20 software-reference destinations all
passed. The `hiari` search, Privacy tables, English-source keyboard visits,
heading links and persisted choices passed; mobile light and desktop dark
screenshots were inspected. Current App labels and exact username lookup are
aligned. All checking-model omissions, wrong example numbers and the one
low-confidence metadata label were adjudicated directly.

German completed the eight-route, 54-unit revision. Its complete 697-route
build, 32 locale browser scenarios and 20 software-reference destinations all
passed. The `freiwillig` search, English-source visits, metadata, headings and
persisted choices passed. Visual review found phone table side-scrolling;
the shared stylesheet now wraps two-column prose while retaining readable
labels and preserving wider-table scrolling and desktop layout. A fresh build
and German browser checkpoint passed, as did 24 additional 320px/390px checks
across English, French, German, Arabic, Dzongkha and Chinese in both themes.
German, Arabic and Dzongkha 320px screenshots were inspected. The repeatable
regression command is `node scripts/check_mobile_policy_tables.mjs`.

Ukrainian completed the eight-route, 54-unit revision. Its complete 697-route
build, 32 locale browser scenarios and 20 software-reference destinations all
passed. The `необов’язкові` search, four Privacy tables, keyboard English-source
visits, heading links and persistent choices passed. Mobile light and desktop
dark screenshots were inspected. Session wording was clarified and numerical
examples and all checking-model omissions were directly adjudicated.

Serbian completed the eight-route, 54-unit revision. Its complete 697-route
build, 32 locale browser scenarios and 20 software-reference destinations all
passed. The `необавезни` search, Privacy table wrapping, English-source keyboard
visits, localized heading links and persistent choices passed. Mobile light
and desktop dark screenshots were inspected. Pool/Market terms and current
App labels, numeric limits and owning-multisig access were checked directly.

Arabic completed the eight-route, 54-unit revision. Its complete 697-route
build, 32 RTL locale browser scenarios and 20 software-reference destinations
all passed, with `اختياريان` search isolation, English-source keyboard visits,
localized anchors and persisted choices. Mobile light and desktop dark
screenshots were inspected. The 24-case narrow-table regression passed again,
including Arabic at 320px and actual wider-table panning. A Markdown emphasis
boundary caught by build preflight was corrected, independently rechecked,
and added to candidate promotion checks before public writes.

Dzongkha completed all eight routes, reconciling its older baseline and
repairing the complete Privacy translation: 206 reviewed units, including
160 policy lines, with 614 retained checking segments. Garbled prose,
untranslated fields, mojibake and incorrect headings were corrected against
the unchanged English source. All 52 low-confidence outputs and additional
checking-model errors were directly adjudicated; no native-speaker or new
counsel approval is asserted. The full 697-route build, 216 retained legacy
anchors, 32 locale browser scenarios, 20 software destinations and 24 narrow
mobile-table cases passed. The `ཁ་པར` search remained Dzongkha-only; current
headings, English-source visits, persistent settings and Tibetan rendering
passed. Mobile light, desktop dark and 320px table screenshots were inspected.
Other policies, Terms, general-documentation editorial review and frozen
publications were not reopened. The App's Arabic Want/Wants catalog values
remain an external follow-up documented in PRODUCTION_FOLLOWUPS.md.

Dutch completed the eight-route, 63-unit revision, including the older live-App
and GEF oversight/copyright baseline. All 214 checking segments and every
changed unit were reviewed. The full 697-route build, 216 legacy anchors,
32 locale browser scenarios and 20 software destinations passed. The
`optioneel` search stayed Dutch-only; tables, English-source keyboard visits,
heading navigation and persistent choices passed. Mobile light and desktop
dark screenshots were inspected.

Hindi completed the eight-route, 63-unit revision with 217 independent
checking segments. The complete 697-route build, 216 legacy anchors, 32 locale
browser scenarios, 20 software destinations and four focused 320px/390px
table cases passed. The `वैकल्पिक` search stayed Hindi-only. Devanagari
rendering, both themes, English-source visits, heading links and persistent
choices passed; mobile light, desktop dark and 320px table screenshots were
inspected. Required multisig signatures, technical powers, unadmitted assets
and local session cleanup were clarified.

Simplified Chinese completed all eight routes and 63 changed units, with
210 independent checking segments. The complete 697-route build, 216 legacy
anchors, 32 locale browser scenarios and 20 software destinations passed.
The `可选` search stayed locale-only. Mobile light and desktop dark
screenshots were inspected; language/theme persistence, English-source
navigation, four Privacy tables and heading links passed. Four focused 320px/390px checks passed, with all three screenshots inspected.
The older Chinese audit now verifies exact preserved source/target hashes and
the current production review separately; no historical hashes were reset.

Traditional Chinese completed all eight routes and 74 changed units, with
231 independent checking segments. The complete 697-route build, 216 legacy
anchors, 32 locale browser scenarios and 20 software destinations passed.
The `選填` search stayed locale-only. Mobile light and desktop dark
screenshots were inspected; language/theme persistence, English-source
navigation, four Privacy tables and heading links passed. Four focused 320px/390px checks also passed, with all three screenshots inspected.
The approved service-provider register and official complaint link are now
included; its inserted heading preserves later bookmarks through tested source
heading matching. All 74 units, including both low-confidence checks, were
reviewed without altering approved legal positions.

Filipino completed all eight routes and 74 changed units, with
236 independent checking segments. The complete 697-route build, 216 legacy
anchors, 32 locale browser scenarios and 20 software destinations passed.
The `opsyonal` search stayed locale-only. Mobile light and desktop dark
screenshots were inspected; language/theme persistence, English-source
navigation, four Privacy tables and heading links passed. Four focused 320px/390px table checks passed; all three screenshots were
inspected. The 74-unit reconciliation includes the approved service-provider
register and complaint link. Balance-plus-input arithmetic, technical owner
powers, optional contacts, exact recipient keys and local session cleanup are
explicit; high-score checking-model inventions were directly adjudicated.

Flemish completed all eight routes and 74 changed units, with
235 independent checking segments. The complete 697-route build, 216 legacy
anchors, 32 locale browser scenarios and 20 software destinations passed.
The `optioneel` search stayed locale-only. Mobile light and desktop dark
screenshots were inspected; language/theme persistence, English-source
navigation, four Privacy tables and heading links passed. Four focused 320px/390px table checks also passed, with all three screenshots
inspected. Flemish App labels, fractional Voucher quantities, required multisig
signatures, all credit-capacity conditions and Privacy boundaries were reviewed.
The test suite now explicitly rejects missing reviews and notice-registry drift
both during rollout and after all languages are current.

All 16 production translation revisions are complete. Their recorded browser
checkpoints total 584 scenarios. The final shared regression passed another 96
page/theme/viewport scenarios and all 20 software destinations without runtime
errors. All 16 focused policy validators and the 24-case mobile-table
regression passed; final Arabic and Dzongkha 320px screenshots were inspected.
The production test suite passes all 10 tests, including missing-review,
notice-registry drift, inserted-heading and historical-source protections.
These are local release checks, not deployment assertions.

Source preflight passes on production Node 22.23.4/npm 10.9.9. The first complete
docs build passed 697 routes, 192 heading aliases, locale checks and the 25 MiB
asset guard (largest file 6.2 MiB). The actual software-docs build also passed with its pinned pnpm 11.25.0 and
Node 24 (largest file 0.83 MiB). Existing English smoke tests passed 32
page/theme/viewport checks with search and PDF links. Focused production tests
passed 96 page/locale/theme/viewport combinations plus 20 software destinations,
including keyboard English-source visits that preserve the saved language.
At that English checkpoint, all 16 focused policy checks passed against their
exact retained English editions. That was preservation evidence, not completion
of the v1.1 translations; the locale rows above record the later revisions.

Final regression checks include the expanded KPI clarification and archived
source checks for the three older Privacy translations. The additional 320px/complex-script checks cover Privacy tables and the dated
paper clarification, including measured notice contrast above 4.5:1. Historical
source payloads preserve Markdown hard breaks without newly tracked trailing
whitespace. Final actual-tree builds and whitespace checks are required before
handoff; their logs are machine-local under `/tmp/clc-production-*`.

## Active: White Paper v1.00 and multilingual completion goal

Resumed on 19 December 2026 at the owner's request to finish this ledger.
Goal: complete the live-service and GEF attribution update in the
website and current PDFs for all 17 languages, one language at a time. Stop
only when all current artifacts are reviewed, consistent and release-validated,
or when the user pauses the work. Deployment remains user-managed.

The new edition is **White Paper v1.00**, dated 3 December 2026. Its opening
identifies the live App, GEF's operator/original-software copyright/network
stewardship roles, and the boundaries between current, proposed and
deployment-dependent capabilities. Approved Terms and policies remain unchanged.

Current PDF names use `Cosmo-Local-Credit-CLC-White-Paper-v1.00.pdf` and
`-<locale>.pdf` suffixes. All 17 v0.9 PDFs keep their existing URLs; their
hashes are checked by the release validator. Their exact TeX sources are
preserved under `white-paper/archive/v0.9/`. Versioned Markdown remains
available through Git at the baseline recorded in the publication registry.

`docs/i18n/white-paper-release.json` controls the publication version/date for
each locale independently of the historical routing rollout. Pending locales
continue serving their reviewed v0.9 web pages/PDFs until their v1.00 update
passes. A current edition must account for every White Paper page against the
frozen English source; the three previously pending legal/compliance chapters
will be reconciled as part of their new paper editions, without altering Terms.

English is the source edition. The table below records each reviewed language
and its full-tree/browser checkpoint. Each locale receives the splash, three
guide changes, reader context and a matching current PDF. No language-by-language
approval wait is required for this goal. Deployment remains user-managed.

| Order | Language | Web / PDF v1.00 | Full-tree / browser checkpoint |
| ---: | --- | --- | --- |
| — | English (`en`) | Reviewed; PDF checked | Passed |
| 1 | French (`fr`) | Reviewed; PDF checked | Passed |
| 2 | Spanish (`es`) | Reviewed; PDF checked | Passed |
| 3 | Portuguese (`pt`) | Reviewed; PDF checked | Passed |
| 4 | Italian (`it`) | Reviewed; PDF checked | Passed |
| 5 | Kiswahili (`sw`) | Reviewed; PDF checked | Passed |
| 6 | German (`de`) | Reviewed; PDF checked | Passed |
| 7 | Ukrainian (`uk`) | Reviewed; PDF checked | Passed |
| 8 | Serbian (`sr`) | Reviewed; PDF checked | Passed |
| 9 | Arabic (`ar`) | Reviewed; RTL/PDF checked | Passed |
| 10 | Dzongkha (`dz`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 11 | Dutch (`nl`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 12 | Hindi (`hi`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 13 | Simplified Chinese (`zh`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 14 | Traditional Chinese (`zh-Hant`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 15 | Filipino (`fil`) | Reviewed; matching v1.00 PDF checked | Full-tree build and 32 browser scenarios passed 19 December |
| 16 | Flemish (`nl-BE`) | Queued | — |

A pause/commit checkpoint must have a passing main working tree. Candidates
stay outside public routes. Do not commit or push automatically; report passed
checkpoints so the user can commit along the way. Review reports live in
`docs/i18n/publication-review.<locale>.json`; source hashes, archived artifact
hashes and per-locale edition state are checked by the normal build.

### Resumed completion checkpoint — 19 December 2026

- Dzongkha: 165 final units compared directly with English, revised for clarity, independently back-translated and adjudicated (50 low-confidence outputs). The complete lead page, summary and compliance chapter were repaired. The matching 72-page v1.00 PDF has embedded Tibetan fonts, correct dates/language metadata and no missing-glyph warnings; cover/body pages were inspected. The complete 697-route build and 32 desktop/mobile/theme browser cases passed.
- Fixed a Dzongkha splash hydration mismatch caused by different Node/Chromium locale data. Statistics retain Tibetan digits and Indian grouping consistently in both runtimes.
- All five video Markdown/DOCX pairs now use the current incoming-swap credit-limit meaning and distinguish Deposit-to-Send from checked contract deposits. Complete DOCX text matches each Markdown exactly (`python3 scripts/check_video_scripts.py`).
- Live production audit reached all 51 splash/Privacy/Terms routes, all 17 isolated searches and 19 software destinations. It confirmed deployed Privacy v1.1 and identified 15 stripped Terms source links plus the Dzongkha hydration issue. Exact findings are in `docs/i18n/deployment-review.2026-12-19.json`; these are findings, not a passing browser release record.
- The 15 Terms notices now use rendered Markdown source links; French, Spanish and Kiswahili also use their reviewed convenience-translation titles. Original legal bodies and exact predecessor text are preserved and checked by the dated Terms reports. A fresh complete release/browser gate remains required for this additional correction.
- Still to complete: the remaining paper editions in the table; the four approved English Terms changes in Traditional Chinese, Filipino and Flemish; localized dated publication clarifications; final all-locale gates and ledger consolidation. App integration and operator compliance remain documented external handoffs.

### Attribution scope and frozen material

GEF's oversight covers shared software, supporting services, platform
standards, catalog moderation and coordination. Issuer promises, independent
Pool responsibilities, technical control and third-party rights remain separate.
Copyright attribution follows the product owner's instruction and does not
replace repository licences or claim third-party ownership. Links use the
requested `https://grassecon.org`.

The inspected local App commit is `d86812b777db4fc45ff87ee98452d5caf6bdaaa9`
and Core commit is `fcfe1aa4efb4d94c0f2d33e2393ff6907ed33f84`. The unfinished
“recent reg…” request is excluded rather than interpreted as a regulation or
registration claim. No sibling repository is edited.

An earlier English-only, web-context checkpoint passed all 697 routes,
Cloudflare size checks and desktop/mobile theme/search checks before the new
edition was authorized. This v1.00 goal supersedes that checkpoint's web-only
scope. Its old immutable PDF editions remain preserved; approved legal texts
remain unchanged. The historical routing and clarity ledgers below remain
review evidence, not permission to mark unrelated legal work complete.

## Cloudflare release repair — 24 November 2026

Commit `eb4e9864fc32633175b914e4247645b8a9b7edb3` included five unfinished
Chinese legal/White Paper sources. The finalizer expected the published
`cosmo-local-credit-clc` heading, while the changed page emitted a different
ID. Hash/notice and other heading failures were also present. Earlier isolated
checks had excluded these files and therefore were not release evidence.

The five pages have now received complete English meaning comparison, Chinese
clarity revision, app-label alignment at `16645b9c03a14ae7bdf3edbb88aca111e9e8b4da`,
and independent back-translation of 528 units. All 15 low-confidence outputs
were manually adjudicated. `docs/i18n/clarity-review.zh.json` records exact
hashes and decisions; the preceding four-page review completes all nine routes.
Only Simplified Chinese is promoted in the older clarity registry.

The Chinese Terms preserve the approved English rights, exceptions and
1 October effective date. Privacy preserves private/public/authenticated field
boundaries and the English-source notice. The White Paper restores the
5 July 2023–20 July 2025 period. Its corrected Chinese HTML/TeX/PDF remains
v0.9, retaining the English publication date of 16 November and recording
24 November 2026 as the corrected translation date. Other published editions
and the English legal sources remain unchanged. Twenty-six additional legacy
heading aliases preserve prior bookmarks, for 189 aliases overall.

`npm run build` now starts with `check:release`: TypeScript, locale/source and
notice checks, heading parity, theme checks, software references, aliases, and
the completed Chinese review. Emitted heading/link checks and the Cloudflare
25 MiB asset guard still run after bundling. The 6144 MB heap setting remains.
`AGENTS.md` requires validation of the complete proposed release tree and keeps
unfinished work outside public routes; hash refreshes cannot stand in for review.

Validation passed against the complete actual working tree with Node 22.23.4
and npm 10.9.9 (installed package versions match the lockfile):

- `npm run build`: all preflight checks and 15 regression tests passed; 17
  splash plus 680 documentation routes emitted. All 1,522 files meet the
  Cloudflare limit (largest: 6.2 MiB); 189 aliases and 17 guide heading links
  are verified against emitted HTML.
- Independent artifact checks: all 697 pages have correct language, direction,
  canonical and reciprocal alternate metadata; all 17 search and LLM indexes
  are isolated by language.
- Negative fixtures containing the actual release sources reject the original
  five drafts, a missing controlling-English notice even after its hash is
  refreshed, and a stale heading map. Each fails before Vocs starts.
- All five Chinese pages pass browser checks at 1440px and 390px in both
  themes: wrapping, heading order, Privacy tables, legacy anchors, localized
  search, PDF download, language/query/heading switching and theme persistence.
  Source links actually open English while preserving the saved Chinese
  preference. A browser-discovered stripped Terms anchor was replaced with
  equivalent Markdown; the shared SSR source-link wrapper prevents source links
  being localized back to their translations. Emitted source links are now
  checked as part of the normal build.
- Chinese TeX matches its generator; the 41-page PDF matches both the build
  output and emitted public asset byte-for-byte. Text extraction, v0.9/dates,
  statistics, formulas, embedded CJK fonts, `zh-CN` metadata, syntax and visual
  page checks pass, with no missing-glyph warnings.
- `git diff --check` passes. All 706 protected public sources and publication
  artifacts outside the authorized Chinese correction remain byte-identical.
  No sibling repository was changed.

Preview: `http://localhost:4174/zh/governance/terms` (this repository's actual
production output). Deployment, committing and pushing remain user-managed.
Traditional Chinese, Filipino and Flemish remain pending only in the separate
older clarity rollout; their completed software-reference work is unchanged.

## Software-reference consolidation — sequential translations

[CLC Developer Docs](https://software.cosmolocal.credit/) is the definitive
software implementation reference. The local software-docs review baseline is
`40a5b7f` (22 November 2026). This site retains participant guidance,
concepts, governance, policies, history, and versioned publications.

- English Protocol overview, Smart contracts, and Network architecture are
  shorter reader guides linked to the implementation reference. Every prior
  heading anchor and route is retained.
- Getting Started, Concepts, the practical example, and Governance mechanics
  replace repeated implementation details with contextual links.
- A web-only note above the English White Paper landing page points to the
  current software reference. Published White Paper sources, LaTeX, PDFs, and
  legal texts remain unchanged. The note is excluded from printing.
- Source hashes, predecessor hashes, per-locale reviewed hashes, and the
  reading note live in `docs/i18n/software-docs-rollout.json`. Pending
  translations retain their reviewed source records; this review does not
  promote the unfinished November clarity translations.
- All nine pre-existing Simplified Chinese clarity pages are now reconciled.
  Four were covered by the software review; the remaining Terms, Privacy and
  three White Paper pages were completed in the 24 November Cloudflare repair
  below. The corrected Chinese PDF matches the web publication.
- The build exposed one pre-existing Dzongkha anchor-map mismatch caused by
  literal Markdown emphasis markers. The heading mapper now parses Markdown
  text, with regression checks; only the affected mapping changed, without
  changing the White Paper heading or publication source.
- English acceptance was confirmed on 23 November 2026. The software-reference
  translations were completed sequentially on 24 November 2026, with the
  validation checkpoint below. This does not complete the separate older
  clarity-review work or deploy the changes.

| Order | Locale | Software-reference cleanup |
| ---: | --- | --- |
| — | English (`en`) | Accepted; validated |
| 1 | French (`fr`) | Current; translation review, build, search, and browser gates passed |
| 2 | Spanish (`es`) | Current; translation review, build, search, and browser gates passed |
| 3 | Portuguese (`pt`) | Current; translation review, build, search, and browser gates passed |
| 4 | Italian (`it`) | Current; translation review, build, search, and browser gates passed |
| 5 | Kiswahili (`sw`) | Current; translation review, build, search, and browser gates passed |
| 6 | German (`de`) | Current; translation review, build, search, and browser gates passed |
| 7 | Ukrainian (`uk`) | Current; translation review, build, search, and browser gates passed |
| 8 | Serbian (`sr`) | Current; translation review, build, search, and browser gates passed |
| 9 | Arabic (`ar`) | Current; translation review, build, search, and RTL browser gates passed |
| 10 | Dzongkha (`dz`) | Current; full controlled-page reconciliation, build, search, Tibetan layout, and legacy-heading gates passed |
| 11 | Dutch (`nl`) | Current; translation review, build, search, browser, and legacy-heading gates passed |
| 12 | Hindi (`hi`) | Current; translation review, build, search, Devanagari layout, and legacy-heading gates passed |
| 13 | Simplified Chinese (`zh`) | Current; overlapping drafts explicitly reconciled; build, search, markup, browser, and legacy-heading gates passed |
| 14 | Traditional Chinese (`zh-Hant`) | Current; translation review, build, search, CJK layout, browser, and legacy-heading gates passed |
| 15 | Filipino (`fil`) | Current; full controlled-guide reconciliation, translation review, build, search, browser, and legacy-heading gates passed |
| 16 | Flemish (`nl-BE`) | Current; translation review, build, search, browser, and legacy-heading gates passed |

The checkpoint history below records the state of each earlier software-only
review. Statements about excluded Chinese work are superseded by the complete
Cloudflare release repair above; they are not current release instructions.

### Traditional Chinese checkpoint — 24 November 2026

All seven guides and the web-only reading note are current. The reviewed
Simplified Chinese guides provided a semantic starting point, followed by a
complete Traditional Chinese clarity revision and comparison with English.
Quoted controls match the committed App catalog at `f9172c63`, including
“取得,” “傳送,” “可存入,” and “通行金鑰.” Independent back-translation covered
320 changed units. All 16 low-confidence results were inspected; unrelated
model additions are absent from the actual translation. Exact hashes and
review decisions are recorded in `docs/i18n/software-review.zh-Hant.json`.

Twenty-six older section destinations are preserved by meaning. The isolated
checkpoint passes TypeScript, localization, heading, theme and regression
checks. The final production build emits 697 routes within the asset limit,
with isolated search and LLM outputs and all 121 compatibility aliases.
Browser checks pass for all seven guides at desktop/mobile widths in both
themes, including CJK wrapping, no visible Markdown delimiters or horizontal
overflow, localized search, reading-note print exclusion, theme persistence,
and equivalent-heading language switching with query preservation. Published
White Paper and approved legal sources are unchanged. The five separate
Simplified Chinese drafts remain untouched and outside this checkpoint.
Filipino is next; older unfinished clarity reviews remain pending.

### Filipino checkpoint — 24 November 2026

The seven guides and web-only reading note are current. The older Introduction
copy was reconciled with the accepted participant journeys, including Offering,
Pangangailangan, the simple three-person example, retirement requests, and
responsibility boundaries. Quoted controls follow committed App catalog
`7d51e3e8`. Independent back-translation covered all 330 revised units; the ten
low-confidence results were directly checked against English. Model-only
liability exclusions and unrelated definitions are absent from the source.
Final clarity edits and protected Quoter labels were independently rechecked.
Exact hashes and decisions are in `docs/i18n/software-review.fil.json`.

Twenty-three former heading destinations are preserved by meaning. TypeScript,
localization/source hashes, heading, theme, and regression checks pass in the
isolated checkpoint. The production build emits 697 routes within the asset
limit and regenerates isolated search/LLM outputs; all 144 compatibility
anchors are present in HTML. Desktop/mobile browser checks pass in both
themes, including text wrapping, localized search, reading-note print
exclusion, query/heading switching, and persistent theme selection. Legal and
publication sources, the five separate Chinese drafts, and older unfinished
clarity-review statuses remain unchanged. Flemish is next.

### Flemish and final checkpoint — 24 November 2026

All 17 software-reference locales are current. Flemish uses the reviewed Dutch
guides as a semantic starting point, with a complete source/clarity comparison
and the committed App vocabulary at `7d51e3e8`: “Portefeuille,” “Verzoek,” and
“Omwisseling bevestigen,” among others. Independent back-translation covered
261 revised units, with all 15 low-confidence results inspected. Nineteen
older heading destinations are preserved. Review decisions and exact hashes
are in `docs/i18n/software-review.nl-BE.json`.

The final consistency pass also clarified one Dutch Concepts paragraph about
making a protection claim; its separate back-translation and review evidence
are retained in `software-review.nl.json`. It corrected 16 Getting Started
Privacy-section links; Dzongkha already used the right destination. All 17
destinations were verified against the localized numbered headings. These
URL-only changes preserve the prose and are explicitly recorded in the
rollout registry, review reports, and manifests. No legal text changed.

The isolated production checkpoint passes TypeScript, localization/source
hashes, heading parity, theme, 15 regression cases, and diff checks. The build
emits 697 routes and 1,521 files; the largest asset is 4.1 MiB, below the
25 MiB limit. All 163 legacy heading aliases and 17 internal heading links
are verified in emitted HTML. An independent check verifies all 697 static
pages' language, direction, canonical and reciprocal alternate metadata, all
17 search indexes' isolation, and revised software references in all 17 LLM
outputs. A fresh final browser matrix passed for all 17 languages at desktop
and mobile widths in both themes; all 17 Privacy links were followed in the
mobile browser. Existing language/query/heading switching, reading-note print
exclusion and theme persistence remain working.

This isolated checkpoint was historical evidence for the software-reference
changes only. It did not validate the complete release tree: five unfinished
Chinese sources were later committed and caused the Cloudflare failure. The
24 November release repair below supersedes those exclusion instructions.
Validate the complete current checkout with `npm run build`; an isolated
checkpoint is never a substitute. Deployment, committing, pushing, and
sibling-repository changes remain user-owned handoffs.

For future per-language updates, use one commit boundary per language.
Deployment and pushing commits remain
user-managed. The workflow is in the [localization guide](docs/i18n/README.md#software-reference-consolidation).

### French checkpoint — 23 November 2026

The seven French guides and web-only reading note are current. All existing
French heading destinations remain intact. The 64 revised units passed a
semantic and clarity review, independent MADLAD back-translation, and direct
comparison with English. Three low-confidence table/introduction units were
reviewed as equivalent wording; no legal responsibility or capability changed.
Exact evidence is recorded in `docs/i18n/software-review.fr.json`; stale
metrics in the affected manifest entries were replaced with the new review.

The isolated checkpoint passes source/hash, localization, heading, theme,
TypeScript, regression, and diff checks. Its production build emits all 697
routes within Cloudflare's asset limit. Browser checks passed for all seven
pages on desktop/mobile in both themes, theme persistence, the French reading
note and print exclusion, French-only search results, and language switching
to the equivalent English heading. Spanish is next. The separate unfinished
Chinese clarity work remains unpromoted.

### Spanish checkpoint — 23 November 2026

The seven Spanish guides and web-only reading note are current, with all
existing heading destinations preserved. The 64 changed units passed semantic
and clarity review, independent MADLAD back-translation, and source comparison.
The one low-confidence introductory sentence was reviewed as equivalent
wording. Back-translation-only additions about CLS/framework downloads were
checked and are absent from the Spanish source. Review hashes and metrics are
recorded in `docs/i18n/software-review.es.json` and the Spanish manifest.

The isolated checkpoint passes the source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. The production build emits all
697 routes within Cloudflare's asset limit. Canonical/alternate/language
metadata, Spanish-only revised search, and `llms` output were verified.
Desktop/mobile browser checks passed in both themes, including persistence,
the localized reading note, print exclusion, search, and equivalent-heading
language switching. Portuguese is next; earlier Chinese work is unchanged.

### Portuguese checkpoint — 23 November 2026

The seven Portuguese guides and web-only reading note are current. All 65
changed units passed semantic and clarity review and independent MADLAD
back-translation; the two low-confidence introduction/table units were
reviewed as equivalent wording. Exact hashes and new metrics are recorded in
`docs/i18n/software-review.pt.json` and the Portuguese manifest.

All previous heading destinations remain present. The corrected quote heading
retains its former MDX anchor; the existing smart-contract settlement heading
is retained because Vocs strips inline HTML aliases from Markdown pages.
Source/hash, localization, heading, TypeScript, theme, regression, and diff
checks pass in the isolated checkpoint. Its production build emits all 697
routes within the asset limit. Metadata, revised LLM output, locale-isolated
search, desktop/mobile light/dark behavior, theme persistence, reading-note
print exclusion, and equivalent-heading switching were verified. Italian is
next. The separate Chinese clarity work remains unchanged and unpromoted.

### Italian checkpoint — 23 November 2026

The seven Italian guides and web-only reading note are current. All 64 changed
units passed semantic and clarity review, independent back-translation, and
comparison with English. The one low-confidence quotation-module label was
confirmed equivalent; model-only additions and incorrect financial expansions
are absent from Italian. Exact hashes and metrics are recorded in
`docs/i18n/software-review.it.json` and its manifest.

The isolated checkpoint passes all source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. Its production build emits
697 routes within the asset limit. All previous heading destinations, locale
metadata, revised LLM content, isolated search, desktop/mobile light/dark
layout, persistence, reading-note print exclusion, and equivalent-heading
switching were verified. Kiswahili is next; earlier Chinese work is unchanged.

### Kiswahili checkpoint — 23 November 2026

The seven Kiswahili guides and web-only reading note are current. All 72
revised units passed semantic and clarity review and independent
back-translation. Shortened definitions and future-credit explanations were
aligned with English on the controlled participant pages. The new White
Paper references use the existing navigation term, “Waraka Mweupe.” No
published paper or legal text changed. Exact source/translation hashes and
review metrics are in `docs/i18n/software-review.sw.json` and its manifest.

The isolated checkpoint passes source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. Its final production build
emits 697 routes within the asset limit. All previous heading destinations,
metadata, revised LLM content, isolated search, desktop/mobile light/dark
layout, persistence, reading-note print exclusion, and equivalent-heading
switching were verified. German is next. Older Chinese clarity work remains
unchanged and unpromoted.

### German checkpoint — 23 November 2026

The seven German guides and web-only reading note are current. All 64 revised
units passed semantic and clarity review, independent back-translation, and
comparison with English. The one low-confidence execution-link unit was
confirmed equivalent; model-only repetitions and additions are absent from
the German source. Exact hashes and new review metrics are recorded in
`docs/i18n/software-review.de.json` and its manifest.

The isolated checkpoint passes source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. The production build emits
697 routes within the asset limit. All previous heading destinations, locale
metadata, revised LLM output, isolated search, desktop/mobile light/dark
layout, theme persistence, reading-note print exclusion, and equivalent-heading
switching were verified. Ukrainian is next. Separate Chinese clarity work
remains unchanged and unpromoted.

### Ukrainian checkpoint — 23 November 2026

The seven Ukrainian guides and web-only reading note are current. All 64
revised units passed semantic and clarity review, independent back-translation,
and comparison with English. Three low-confidence table/link units were
confirmed equivalent. Model omissions and substitutions were checked against
the actual source; owner withdrawals, issuer duties and separate Pool control
remain explicit. Exact hashes and new metrics are recorded in
`docs/i18n/software-review.uk.json` and its manifest.

The isolated checkpoint passes source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. Its production build emits
697 routes within the asset limit. Existing heading destinations, metadata,
revised LLM output, isolated search, desktop/mobile light/dark layout, theme
persistence, reading-note print exclusion, and equivalent-heading switching
were verified. Serbian is next; separate Chinese clarity work is unchanged.

### Serbian checkpoint — 23 November 2026

The seven Serbian guides and web-only reading note are current. All 64 revised
units passed semantic and clarity review, independent back-translation, and
source comparison. Four low-confidence units were confirmed equivalent.
Redemption wording now means using a Voucher with its issuer, avoiding a cash
buyback implication; depositor wording avoids implying investment. These two
clarifications were independently rechecked. Exact hashes and metrics are in
`docs/i18n/software-review.sr.json` and its manifest.

The isolated checkpoint passes source/hash, localization, heading,
TypeScript, theme, regression, and diff checks. The final production build
emits 697 routes within the asset limit; corrected server and client text were
explicitly checked for agreement. All existing heading destinations, metadata,
revised LLM output, isolated search, desktop/mobile light/dark layout, theme
persistence, reading-note print exclusion, and equivalent-heading switching
passed without hydration errors. Arabic is next. The separate Chinese
clarity work remains unchanged and unpromoted.

### Arabic checkpoint — 23 November 2026

The seven Arabic guides and web-only reading note are current. All 68 revised
units passed semantic and clarity review, independent back-translation, and
comparison with English. Six low-confidence results were confirmed equivalent
after accounting for clause order and model omissions. The controlled example
now includes the Want publisher and the complete issuer, Steward and Holder
responsibilities. Review hashes and metrics are recorded in
`docs/i18n/software-review.ar.json` and its manifest.

The browser gate exposed an existing RTL desktop logo positioned over the
language/theme controls. The docs-owned RTL compatibility styles now mirror
that logo into the correct side. The final production build emits 697 routes
within the asset limit. Source/hash, localization, heading, TypeScript, theme,
regression, diff, metadata, previous-anchor and revised LLM checks pass in the
isolated checkpoint. Browser checks verify isolated Arabic search,
desktop/mobile light/dark layout, persistence, reading-note print exclusion,
and equivalent-heading switching. Additional RTL checks at 1440, 390 and 320px
confirm clickable controls, the physical mobile control order, a sticky bar,
LTR technical identifiers and no horizontal overflow. Dzongkha is next;
separate Chinese clarity work remains unchanged and unpromoted.

### Dzongkha checkpoint — 23 November 2026

The seven controlled Dzongkha guides and web-only reading note are current.
The older copy required full meaning reconciliation: wallet/bank confusion,
profit and guarantee implications, and responsibility omissions could not be
resolved by adding software links alone. All 371 revised units were compared
directly with English. The independent MADLAD report retains its 140
low-confidence results and known model errors; those scores were diagnostic,
not used as proof of correctness. Exact hashes and review evidence are in
`docs/i18n/software-review.dz.json` and the refreshed locale manifest.

The read-only app vocabulary check used commit `d54c667c`. Valid Dzongkha
labels are retained. The app's Want value contains Arabic script, so the
guides explain it in Dzongkha; the untranslated “Request retirement” label is
quoted and explained. These app catalog observations are external follow-up.
Terms, policies, White Paper publication sources, LaTeX and PDFs are unchanged.

All 64 former heading IDs are preserved in static HTML and client navigation
through the shared heading-alias registry. Bookmarked headings switch to the
equivalent English section. The isolated checkpoint passes TypeScript,
localization/source hashes, heading parity, theme, regression and diff checks.
The production build emits 697 routes and stays within the asset limit;
localized search and LLM outputs are regenerated. Browser checks cover all
seven guides in desktop/mobile light/dark modes, Tibetan glyphs and wrapping
at 1440/390/320px, native heading styles, print exclusion, and no overflow or
hydration errors. French and Arabic regression checks also pass. Dutch is
next. Separate Chinese clarity work remains unchanged and unpromoted.

### Dutch checkpoint — 23 November 2026

The seven Dutch guides and web-only reading note are current. All 79 revised
units passed semantic and clarity review, independent back-translation, and
direct source comparison, including the five low-confidence results. The
committed app glossary at `d54c667c` was checked read-only; the guides now use
“Besteden” for Spend. Fee/tax, valuation, upgrade and contract-power wording
was corrected within the controlled routes. Review evidence and actual hashes
are in `docs/i18n/software-review.nl.json` and its locale manifest.

The isolated checkpoint passes TypeScript, localization/source hashes,
heading parity, theme, regression and diff checks. Its production build emits
697 routes within the asset limit and regenerates localized search/LLM data.
Desktop/mobile light/dark browser checks pass for all seven guides, theme
persistence, isolated Dutch search, the reading note and print exclusion.
Five corrected headings retain their old destinations; all 69 aliases across
Dzongkha and Dutch are present in static HTML, and bookmarked headings switch
to the equivalent English section. No frozen legal/publication sources or
sibling files changed. Hindi is next; separate Chinese work remains untouched.

### Hindi checkpoint — 23 November 2026

The seven Hindi guides and web-only reading note are current. All 124 revised
units passed direct English comparison, clarity review and independent
back-translation, including the five final low-confidence results. The
committed app glossary at `d54c667c` was checked read-only. The controlled
guides now consistently explain inventory, Pool capacity, retirement,
governance responsibilities and collateral-based future credit arrangements.
Exact hashes and review evidence are in `docs/i18n/software-review.hi.json`
and the refreshed Hindi manifest.

The isolated checkpoint passes TypeScript, localization/source hashes,
heading parity, theme, regression and diff checks. The production build emits
697 routes within the asset limit and regenerates isolated search/LLM data.
Browser checks pass for the seven guides, both themes, theme persistence,
Hindi search, the reading note and print exclusion. Devanagari layout was
checked at 1440/390/320px without overflow. The two corrected Hindi headings
retain their former IDs, and bookmarked headings switch to English correctly;
all 71 compatibility aliases are verified in static HTML. Frozen legal and
publication sources remain unchanged. Simplified Chinese is next, with its
separate unfinished clarity work preserved for explicit reconciliation.

### Simplified Chinese checkpoint — 23 November 2026

The seven Simplified Chinese guides and web-only reading note are current.
The four overlapping clarity drafts were retained and explicitly reconciled
against English and committed baseline `61659cb`; they were not promoted by
refreshing hashes alone. All 302 final changed units passed direct meaning
and clarity review plus independent back-translation, including 17
low-confidence results. Exact source/translation hashes, the original draft
hashes, excluded-file hashes and review decisions are in
`docs/i18n/software-review.zh.json`. Quoted controls follow the committed app
catalog at `d54c667c`, including its non-literal “可存入” label for Credit.

The review preserves participant and legal boundaries, distinguishes
exchange from redemption presentment, fulfillment and discharge, and keeps
the Chinese explanation beside the protected English route illustration.
Twenty-four former heading destinations are mapped by meaning, including
sections moved when the guide expanded. All draft heading destinations remain
available. Browser review also caught visible CJK Markdown delimiters; spacing
was corrected and a parser-based guard added for the controlled guides.

The final isolated checkpoint passes TypeScript, localization/source hashes,
heading parity, theme, 15 regression cases and diff checks. Its rebuilt output
contains 697 routes within the asset limit, regenerated isolated search/LLM
data, and all 95 compatibility anchors. Browser checks pass for all seven
guides in both themes, theme persistence, isolated Chinese search, the reading
note and print exclusion. Additional checks at 1440/390/320px confirm CJK
wrapping, no literal Markdown markers or horizontal overflow, and correct
English destinations for old bookmarks. Traditional Chinese is next.

The five files that were unfinished at that historical checkpoint were:

- `docs/pages/zh/governance/terms.md`
- `docs/pages/zh/governance/privacy.md`
- `docs/pages/zh/white-paper/index.mdx`
- `docs/pages/zh/white-paper/executive-summary.md`
- `docs/pages/zh/white-paper/chapter-17-legal-compliance-note.md`

At that checkpoint these five unfinished files still caused eight hash/notice
failures and stale heading mappings in the main checkout. That incomplete
release state is resolved by the 24 November Cloudflare repair. Their meaning
review, source hashes, compatibility anchors and corrected Chinese PDF are now
tracked together; there are no current instructions to exclude these files.

### English checkpoint verification — 23 November 2026

The English cleanup passed in an isolated checkout containing this change and
excluding the nine pre-existing Chinese edits:

- TypeScript, localization/source-hash, heading-map, theme, and diff checks.
- Eight regression cases for reviewed-source pinning and Markdown heading IDs.
- Production build: 17 splash routes and 680 documentation routes; all 1,572
  emitted files pass Cloudflare's 25 MiB limit (largest: 4.3 MiB).
- Canonical, alternate, and language metadata for all 119 affected
  route/locale combinations; revised English search and `llms` content.
- Live software destinations and all four linked section anchors.
- Browser checks for seven English guides, desktop/mobile light and dark
  themes, theme persistence, print exclusion, the legacy fee anchor, mobile
  navigation, English/French transitions, and the White Paper reading note.
- No changes to White Paper publication sources, LaTeX/PDFs, approved legal
  texts, or sibling repositories.

At this English checkpoint, the main working tree contained nine unfinished
Chinese edits and 12 existing hash/notice failures. Its original Chinese diff
was verified unchanged then. The later Simplified Chinese checkpoint above
records the explicit four-guide reconciliation and the five drafts subsequently
completed by the Cloudflare release repair above.

### Differences recorded during consolidation

| Topic | Observed difference | Treatment here |
| --- | --- | --- |
| Commitment Pool | Software docs use `SwapPool` as software shorthand; public/legal docs describe the governed arrangement and its contract separately. | Retain the responsibility distinction in participant explanations. |
| Routing eligibility | The November review described verified, relative-priced Pools and an explicit plain-token allowlist. The software routing page describes relative/no-quoter Pools and non-expiring GiftableToken vouchers; its configuration reference also documents `router.plain_erc20`. | Remove local eligibility specifications and link to the definitive software reference. The software owner can reconcile its own page-level details. |
| Fee-controller scope | The old local reference described generic optional contract composition; software docs describe the shared controller in CLC deployments. | Retain only participant-facing fee disclosures and link to the software mechanics. |
| Routing parameters and records | Local pages repeated hop limits, quote expiry, prepared calls, wallet types, settlement fields, and service internals. | Keep the participant journey and outcomes; link to the maintained technical pages. |

This pass changes no sibling repository and does not amend approved legal
positions or the published White Paper. The earlier ledgers below describe
their own review baselines, separately from this new cleanup.

## Fixed baselines

- Supported site locales: English (`en`), Arabic (`ar`), German (`de`),
  Dzongkha (`dz`), Spanish (`es`), Filipino (`fil`), French (`fr`), Hindi
  (`hi`), Italian (`it`), Dutch (`nl`), Flemish (`nl-BE`), Portuguese (`pt`),
  Serbian (`sr`), Kiswahili (`sw`), Ukrainian (`uk`), Simplified Chinese
  (`zh`), and Traditional Chinese (`zh-Hant`).
- Translated-policy baseline: `clc-app` commit
  `704480cf2173dd9d95f3feadda3748999df2b072` and `clc-core` commit
  `aee51f6c41c2aaee52d17fe533113a93f7a9d503`.
- Current English product-review baseline: `clc-app` `origin/develop` commit
  `28ba4cb22182a22c2781ca24af1aa8c0291b3339`, local clean `clc-core`
  commit `d2f6c45614573a8f2145121c845b74d750c9faa0`, and Protocol v1.1.0
  commit `ce090fd3d5a7493c726fb939da39af15ef1c9d7c`.
- Production-routing audit baseline: `clc-app` `master` commit
  `b5f337f3c2d7bc508d11f35126ad2175b6c717eb`, `clc-core` `master`
  commit `ef0f0067ce3ac8f254d33b7f974304510a439aab`, and Protocol
  v1.1.0 commit `ce090fd3d5a7493c726fb939da39af15ef1c9d7c`.
- English controls the policy suite and all convenience translations.
- The current build contains 17 splash routes and 680 documentation routes.
  Complete four-policy sets exist in all 16 translated locales, but their
  Privacy Notices remain pinned to the prior reviewed English source pending
  reconciliation.
- The existing 36-page documentation translations remain structurally
  validated against their last reviewed source. The English clarity review
  on 17 November materially changed nine routes; those translations remain
  pinned to their previous reviewed source until they are reconciled one
  language at a time. The controlled registry is
  `docs/i18n/english-review-rollout.json`.
- Policy Version 1.0 uses 9 November 2026 as its publication and effective
  date. If production deployment happens later, update both dates and every
  dependent policy hash before publishing.

## Video scripts

Markdown is authoritative; each source has a matching DOCX export.

| Script | Markdown | DOCX | Product review |
| --- | --- | --- | --- |
| Original doctor/farmer social introduction | Complete | Complete | Complete |
| Original doctor/farmer Wants and Pool explainer | Complete | Complete | Complete |
| Short dentist–farmer–mechanic Unboxing edit | Complete | Complete | Complete |
| Full dentist–farmer–mechanic Unboxing | Complete | Complete | Complete |
| Community-owned Health Market follow-up | Complete | Complete | Complete |

## English legal suite

| Item | Status | Evidence or next action |
| --- | --- | --- |
| Policy hub, Privacy Notice, Data Protection Policy, and Child Safeguarding Policy | English review updated | Version 1.0 remains the legal baseline. The Privacy Notice now has a verified current-service register and direct ODPC complaint link; child-data guidance points to the current guidance note. |
| Factual product audit | Current | Retirement, routing eligibility, and acceptance controls were checked against the current App/Core commits above. |
| Counsel-approved legal structure | Approved | The product owner confirmed approval of the revised English legal text on 17 November 2026. |
| Terms v1.1 | Factual corrections prepared | Publication and effective date remain 1 October 2026. Current acceptance controls and the reviewed retirement lifecycle are described without claiming a durable versioned acceptance record. |
| Translation status | Reconciliation required | Privacy Notice and Terms convenience translations remain pinned to their previous approved English source. Do not present them as translations of the revised English text yet. |
| Production deployment | Translation reconciliation in progress | Reconcile and validate each convenience translation before deploying this English-review batch. |

## Policy localization ledger

“Release-ready” means all four policy pages are present, reconciled to the
frozen English source, carry the English-controls notice, and pass the focused
repository validator. “Deployed” and “App handoff” remain separate operational
steps.

| Order | Locale | Translation | Verification | Release readiness | Deployment | App link handoff |
| ---: | --- | --- | --- | --- | --- | --- |
| — | English (`en`) | Revised source approved | Current product audit complete | Release-ready | User-managed | External follow-up |
| 1 | French (`fr`) | Reconciled to the approved English review | Focused checks and localized PDF passed | Release-ready | User-managed | External follow-up |
| 2 | Spanish (`es`) | Reconciled to the approved English review | Focused checks and localized PDF passed | Release-ready | User-managed | External follow-up |
| 3 | Portuguese (`pt`) | Reconciled to the approved English review | Focused checks, production build, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 4 | Italian (`it`) | Reconciled to the approved English review | Focused checks, production build, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 5 | Kiswahili (`sw`) | Reconciled to the approved English review | Focused checks, production build, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 6 | German (`de`) | Reconciled to the approved English review | Focused checks, production build, browser smoke test, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 7 | Ukrainian (`uk`) | Reconciled to the approved English review | Focused checks, production build, browser smoke test, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 8 | Serbian (`sr`) | Reconciled to the approved English review | Focused checks, production build, browser smoke test, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 9 | Arabic (`ar`) | Reconciled to the approved English review | Focused checks, production build, RTL browser smoke test, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 10 | Dzongkha (`dz`) | Reconciled to the approved English review | Product-owner acceptance of the prior machine translation, targeted source reconciliation, foreign-script cleanup, and focused checks passed | Release-ready | User-managed | External follow-up |
| 11 | Dutch (`nl`) | Reconciled to the approved English review | Focused checks and localized PDF passed | Release-ready | User-managed | External follow-up |
| 12 | Hindi (`hi`) | Reconciled to the approved English review | NLLB back-translation, legal-meaning review, focused checks, and localized PDF passed | Release-ready | User-managed | External follow-up |
| 13 | Simplified Chinese (`zh`) | Reconciled to the approved English review | Complete legal-meaning review and independent back-translation; see 24 November release repair | Release-ready; full-tree build and browser checks passed 24 November | User-managed | External follow-up |
| 14 | Traditional Chinese (`zh-Hant`) | Final | App-vocabulary alignment, independent back-translation, complete low-confidence review, and focused checks passed | Prior release only; Privacy reconciliation pending | User-managed | External follow-up |
| 15 | Filipino (`fil`) | Final | Focused checks passed | Prior release only; Privacy reconciliation pending | User-managed | External follow-up |
| 16 | Flemish (`nl-BE`) | Final | Focused checks passed | Prior release only; Privacy reconciliation pending | User-managed | External follow-up |

## English clarity-review rollout

The 17 November review improved the English learner path, splash hierarchy,
current App behavior, legal discoverability, White Paper structure, and page
metadata. The affected routes are Getting Started, Concepts, the practical
example, Protocol network architecture, Privacy Notice, Terms, the White Paper
landing page, Executive Summary, and legal/compliance chapter.

English, French, Spanish, Portuguese, Italian, Kiswahili, German, Ukrainian, Serbian, Arabic, Dzongkha, Dutch, Hindi, and Simplified Chinese are current. The remaining 3 translated locales (Traditional Chinese, Filipino, and Flemish) are deliberately marked
`pending` for these nine routes in `docs/i18n/english-review-rollout.json`.
Their files, hashes, search content, and links remain usable at the last
reviewed version; validators must not silently promote them to the new English
source. Reconcile one locale at a time using the established semantic,
clarity, protected-token, and back-translation workflow.

The splash layout improvement applies to every locale because it changes the
shared component. The revised English splash copy is the new source copy; its
localized equivalents should be updated during the same per-language pass.

The revised English Terms and Privacy Notice were approved on 17 November
2026. Translation reconciliation is now the only repository gate for this
batch.

## Production-routing documentation rollout

White Paper v0.9 is dated 16 November 2026. It documents the production
App/Core route workflow while keeping the Protocol v1.1.0 Solidity
`SwapRouter` quote-only. The rollout registry is
`docs/i18n/routing-rollout.json`. All 17 locales are now marked current. The
registry still enforces that any future pending locale remains pinned to its
last reviewed pages, manifest hashes, search/LLM output, and PDF until that
locale is reconciled.

| Order | Locale | Routing pages | White Paper | PDF | Release status |
| ---: | --- | --- | --- | --- | --- |
| — | English (`en`) | Updated and evidence-audited | v0.9 | v0.9 verified | Current source; release gate passed |
| 1 | French (`fr`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 2 | Spanish (`es`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 3 | Portuguese (`pt`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 4 | Italian (`it`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 5 | Kiswahili (`sw`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 6 | German (`de`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 7 | Ukrainian (`uk`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 8 | Serbian (`sr`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 9 | Arabic (`ar`) | Reconciled and reviewed, including RTL terminology and layout | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 10 | Dzongkha (`dz`) | Reconciled and reviewed, including app terminology and Tibetan-script checks | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 11 | Dutch (`nl`) | Reconciled and reviewed | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 12 | Hindi (`hi`) | Reconciled and reviewed, including Devanagari terminology and PDF font checks | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 13 | Simplified Chinese (`zh`) | Reconciled and reviewed, including app terminology and CJK PDF font checks | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 14 | Traditional Chinese (`zh-Hant`) | Reconciled and reviewed, including app terminology, Traditional-script review, and CJK PDF font checks | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 15 | Filipino (`fil`) | Reconciled and reviewed, including app terminology and natural-language corrections | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |
| 16 | Flemish (`nl-BE`) | Reconciled against the reviewed Dutch edition and aligned with Flemish App terminology | v0.9 | v0.9 verified | Current; release gate passed 17 November 2026 |

### Routing release gate for one locale

- Reconcile every route listed in the routing rollout registry with the v0.9
  English source and the shared terminology.
- Update the localized v0.9 notice, archive page, navigation-visible content,
  source hashes, heading map, isolated search data, and `llms` output.
- Generate and inspect that locale's v0.9 LaTeX and PDF while retaining its
  v0.8 PDF as an archived artifact.
- Mark the locale `current` only after focused route checks, back-translation,
  a production build, PDF text/font checks, and `git diff --check` pass.

### Repository completion gate

The earlier production-routing rollout remains complete in all 17 locales.
The subsequent English clarity review is a separate controlled rollout and is
not complete until its nine changed routes have been reconciled in all 16
translated locales. The revised English legal text was approved on 17
November 2026.

## Remaining external handoff

1. Reconcile the nine English-review routes and splash copy one locale at a time.
2. Run the final repository and browser gate, then deploy the docs.
3. Verify the policy routes and localized navigation on the production domain.
4. After deployment, update `clc-app` so localized About, Terms, and Privacy
   links use only deployed documentation locales. That App change is an
   external handoff, not unfinished documentation work.
5. When a final public URL and captions or transcript are available for a
   current CLC explainer, review whether it should replace or supplement the
   historical commitment-pooling video on the splash page.

## Release gate for one policy locale

- All four pages match the current English source structure and hashes.
- Names, citations, dates, emails, routes, identifiers, and legal boundaries
  are protected.
- The convenience-translation notice links to the English source and states
  that English controls unless applicable law requires otherwise.
- Public/private resource fields, recipient lookup, blockchain permanence,
  lawful bases, transfers, retention, complaints, and safeguarding reporting
  retain the English meaning.
- Navigation, heading mappings, search, canonical/alternate metadata, and
  locale-specific `llms` output are present.
- The focused validator and final repository gate pass.
