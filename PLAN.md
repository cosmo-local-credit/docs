# Repository completion ledger

Updated 19 December 2026. Repository work is complete and release-validated. The complete
working tree passed its production build and closing browser verification. Commit, push and
deployment remain owner-managed.

The site has 17 localized splash pages and 680 documentation routes:
40 documentation pages per language. English is the controlling source and
has no `/en/` prefix. The App and docs locale registries match.

## Completion checklist

- [x] Reconcile the production guidance and four-policy suite in every locale,
  including Privacy Notice v1.1. Evidence: `docs/i18n/production-alignment.json`
  and `production-review.<locale>.json`.
- [x] Reconcile all nine English clarity-review routes. There are no pending
  locales in `docs/i18n/english-review-rollout.json`. Unrelated reviewed
  translations are preserved; the existing 36-page corpus was not reopened
  for a new complete editorial review.
- [x] Complete White Paper v1.00 in all 17 languages with matching web text,
  tracked LaTeX and PDFs. English publication: 3 December 2026. The seven
  resumed translations: 19 December 2026. Exact evidence:
  `docs/i18n/white-paper-release.json` and `publication-review.<locale>.json`.
- [x] Preserve the English v1.00 publication and archived editions. Keep the
  current credit-limit correction outside the preserved paper and PDF.
- [x] Translate that dated clarification into all 16 non-English languages,
  with equivalent Concepts anchors and locale-specific `llms` output. All
  80 changed units are independently checked and directly reviewed in
  `docs/i18n/production-publication-notices.review.json`.
- [x] Repair translated Terms source links and outdated draft notices.
  Reconcile four approved English changes in Traditional Chinese, Filipino
  and Flemish. Correct the specifically identified malformed definitions and
  Dzongkha implementation paragraphs while preserving other body lines.
  Evidence: `docs/i18n/terms-review.<locale>.json` and exact source snapshots.
- [x] Harden language-selector Escape handling before list focus moves and
  add the trigger-focus regression to the closing browser gate.
- [x] Fix Dzongkha statistics hydration across Node and Chromium, preserving
  Tibetan digits/grouping without suppressing errors.
- [x] Correct the five English video scripts' incoming-swap limit and
  Deposit-to-Send explanations. Regenerate all DOCX files and verify complete
  text equivalence. See `video-scripts/review.2026-12-19.json`.
- [x] Verify all 17 PDFs: syntax, embedded fonts, language, extracted text,
  freshly generated TeX and final build/public byte equality. Repair the
  Dzongkha navigation index with unchanged text and a reproducible result.
  Evidence: `docs/i18n/publication-artifacts-review.2026-12-19.json`.
- [x] Prepare the App URL contract and verify the committed App locale set:
  `docs/i18n/app-link-handoff.2026-12-19.json`.
- [x] Finish the final 697-route production build, Cloudflare asset guard and
  browser check against this complete working tree.
- [x] Record closing verification evidence and mark this ledger complete.

## Language ledger

“Current” means reviewed repository content. The previous production-alignment
revision and Privacy v1.1 are verified live in every language. Newly completed
publication/Terms repairs still need the owner's deployment. App-link
implementation is a separate handoff.

| Order | Language | Web / policies | PDF | Review checkpoint |
| ---: | --- | --- | --- | --- |
| — | English (`en`) | Current source | v1.00 verified | Frozen source and publication verified |
| 1 | French (`fr`) | Current | v1.00 verified | Earlier full gate; targeted Terms follow-up reviewed |
| 2 | Spanish (`es`) | Current | v1.00 verified | Earlier full gate; Terms source link corrected |
| 3 | Portuguese (`pt`) | Current | v1.00 verified | Earlier full gate; Terms source link corrected |
| 4 | Italian (`it`) | Current | v1.00 verified | Earlier full gate; targeted Terms follow-up reviewed |
| 5 | Kiswahili (`sw`) | Current | v1.00 verified | Earlier full gate; targeted Terms follow-up reviewed |
| 6 | German (`de`) | Current | v1.00 verified | Earlier full gate; Terms source link corrected |
| 7 | Ukrainian (`uk`) | Current | v1.00 verified | Earlier full gate; Terms source link corrected |
| 8 | Serbian (`sr`) | Current | v1.00 verified | Earlier full gate; Terms source link corrected |
| 9 | Arabic (`ar`) | Current; RTL | v1.00 verified | Earlier full gate; Terms source link corrected |
| 10 | Dzongkha (`dz`) | Current | v1.00 verified | Build and 32 browser cases; Terms/PDF-index follow-ups verified |
| 11 | Dutch (`nl`) | Current | v1.00 verified | Build and 32 browser cases; Terms follow-up reviewed |
| 12 | Hindi (`hi`) | Current | v1.00 verified | Build and 32 browser cases; Terms follow-up reviewed |
| 13 | Simplified Chinese (`zh`) | Current | v1.00 verified | Build and 32 browser cases; prior clarity review retained |
| 14 | Traditional Chinese (`zh-Hant`) | Current | v1.00 verified | Build and 32 browser cases; three chapters fully reviewed |
| 15 | Filipino (`fil`) | Current | v1.00 verified | Build and 32 browser cases; summary/Terms reconciliation |
| 16 | Flemish (`nl-BE`) | Current | v1.00 verified | Three chapters fully reviewed; build and 32 browser cases passed |

The normal build checks source hashes, headings, navigation, metadata,
localized search and machine-readable indexes. Historical routing, policy and
software-reference reports remain evidence for their original versions.

## Validation

Use Node 22.23.4 and npm 10.9.9, matching production.

```bash
npm run build
git diff --check
python3 scripts/check_video_scripts.py
python3 scripts/check_current_publication_artifacts.py --report /tmp/clc-publication-artifacts.json
```

The build includes production protection, typechecking, locale/source hashes,
heading parity, theme contrast, software links, Chinese clarity evidence,
dated notes, emitted anchors and the Cloudflare 25 MiB limit. All 16 focused
policy validators also pass. PDF/DOCX checks are maintainer checks; Cloudflare
does not need TeX, Pandoc or translation models.

`scripts/check_publication_browser.mjs <locale>` checks 32 page/viewport/theme
combinations. `scripts/check_completion_browser.mjs` checks all 17
splash/Privacy/Terms sets, isolated search, keyboard English-source visits,
narrow mobile menus/outline/focus and definitive software destinations.
Set `CLC_DOCS_PREVIEW_URL` to the preview or production origin.

Closing evidence: `docs/i18n/completion-review.2026-12-19.json`. All gates
passed: 51 acceptance routes, 17 isolated searches, 54 narrow mobile checks,
16 keyboard English-source visits and 19 software destinations. Local
verification does not establish a new deployment.

## Baselines and merged documentation

- Production App: `a0d24a870cd16dd1f2601453fe503baa1e98d57d`.
- Reviewed App `develop`: `3ece6dd6445cdc39450f67224025e819a9ce51de`;
  its committed registry contains the same 17 locales.
- Core behavior audit: `3544fcbcc44211633e24d60510994beca9afbdac`.
- Protocol v1.1.0: `ce090fd3d5a7493c726fb939da39af15ef1c9d7c`.
- Previous deployed docs: `972bc8b4cf03827ee99160d9ecd1d009bcfe6ae7`;
  software-docs: `3cb4f439539f51551a28d1ef7c371124b98aefc3`.
- Tracker [PR 12](https://github.com/cosmo-local-credit/eth-tracker/pull/12)
  and Core [PR 91](https://github.com/cosmo-local-credit/clc-core/pull/91)
  are merged. Both changed Markdown only. Other authorized supporting Markdown
  commits are recorded in `PRODUCTION_DOCS_FOLLOWUP_CHECKPOINT.json`.

This completion work changes no App, Core, Protocol or other runtime code.
The approved English Terms v1.1 and its 1 October 2026 effective date remain
unchanged. Policy legal positions remain the approved English source; the
Privacy production revision and translations retain their own review scope.

## Owner-managed release and external handoffs

1. Commit, push and deploy this completed docs candidate. The live audit found
   stripped Terms source links and a Dzongkha hydration error; fixes are
   verified locally, not claimed deployed. Re-run the completion browser
   check against production afterward.
2. Implement selected-App-locale About, Terms and Privacy URLs using the
   handoff JSON. English stays unprefixed. Keep `clc.locale` and
   `clc.docs.locale` independent; verify App-side checks in that repository.
   The current App has static About/Terms URLs and no dedicated Privacy URL.
   Existing docs URLs do not prove App integration.
3. Operator inventories, historical profile notice/consent handling, runtime
   message improvements, upstream schemas and a future paper edition remain
   recommendations in `PRODUCTION_FOLLOWUPS.md`. They are outside this
   documentation-only goal and are not silently marked implemented.

## Future work

Use [the localization guide](docs/i18n/README.md) for conventions, terminology,
review requirements and commands. Keep the model cache machine-local and
unfinished candidates outside `docs/pages/`. Future revisions and new App
languages continue one reviewed language at a time, without a new framework
or runtime translation service.

The prior long ledger is preserved in
[the archived working history](docs/i18n/rollout-history.2026-12-19.md).
Its interim statuses are historical; this file and current registries describe
the completion state.
