# Follow-ups outside the website correction

Source-code, operational and training follow-ups below remain recommendations.
Following the owner's authorization on 19 December 2026, Markdown-only
corrections have been committed and pushed in Protocol, Core, ETH Tracker,
ETH Indexer and the simulator. Their exact checkout commits and changed files are recorded in
[the documentation checkpoint](PRODUCTION_DOCS_FOLLOWUP_CHECKPOINT.json).
Every changed file in those five repositories is `.md`; their whitespace
checks pass. No source code, Solidity, ABI, generated schemas, migrations,
tests, model behavior, frozen results or deployment files changed. Those
separate repository edits have verified signed commits and remote branch tips.

Source snapshots and website decisions are recorded in
[the production audit](PRODUCTION_ALIGNMENT_AUDIT.md).

## App and translations

- Scope exhausted-limit messages in mobile `pool-swap-page.tsx` and desktop
  `pool-swap-column.tsx` to **incoming swap capacity**. “No more can be added”
  is inaccurate for ordinary sends.
- Correct comments/help in the Voucher editors, Credit panels, holdings views,
  admin posture warnings, and core headroom helpers. Preserve actual balances
  above the threshold and distinguish zero, absent, and unknown limits.
- Keep the current Deposit-to-Send workflow explicit. Review unused checked
  deposit builders separately; do not rewire the live action or remove an ABI
  as part of a wording fix.
- Use the normal extraction/review workflow for visible message changes in
  all 17 App catalogs. Test both desktop/mobile and maintain displayed units.
- Keep localized documentation handoffs tied to deployed, reviewed revisions.
  A locale's older Privacy translation is not automatically v1.1 because its
  URL exists. All 16 translations are now reconciled and validated locally
  against Privacy v1.1. The 19 December live audit verified that revision in all
  17 languages. The new publication/Terms repairs still need deployment, and
  App-link integration remains external. See the exact URL handoff in
  `docs/i18n/app-link-handoff.2026-12-19.json`.
- Correct the Dzongkha App catalog's `Want` and `Wants` entries: production
  commit `a0d24a870cd16dd1f2601453fe503baa1e98d57d`,
  `packages/i18n/src/catalogs/dz/messages.po`, currently contains Arabic
  `طلب` and `الطلبات`. The docs retain the established Dzongkha
  `དགོས་མཁོ` with the English `Want` identifier instead of copying that error.
  This is an App translation follow-up; no App catalog is changed here.

## Core API and event reporting

- Synchronize the upstream API reference/OpenAPI with implemented holder,
  all-resource listing/moderation, and conversation/Helpdesk/block/report
  routes. The software website vendors the exact existing production snapshot
  and openly documents these omissions rather than patching invented schemas.
- Clarify `deposit_cap` descriptions and activity labels without renaming
  response fields or reason identifiers.
- Preserve existing token-transfer-driven router reconciliation. Characterize
  over-threshold balances, zero headroom and an eligible output direction
  before adding tests that duplicate existing coverage.
- Distinguish ordinary transfers, checked `Deposit` events, swap inputs and
  derived `deposited` activity. Preserve de-duplication; do not infer missing
  activity solely from the absence of a raw Pool event.
- The Markdown tracker/indexer data-guide corrections are pushed; Tracker PR 12
  and Core PR 91 are also merged to master. Source-comment changes remain a
  separate follow-up. Recognized-contract
  coverage is not detection of every arbitrary asset.

## Protocol

- The Markdown specification now distinguishes checked callers from token-wide
  receipt. Qualifying historical `Limiter`/`ILimiter`/`SwapPool` source comments
  remains a separate change.
- Keep executable logic, admission policy, ABI and arithmetic unchanged.
- Identify or add focused characterization tests for a plain-token direct
  receipt above the limit, checked refusal, no reciprocal output/Pool Deposit
  from the direct send, and a valid reverse exchange restoring headroom.

## Operator and legal follow-up

- Confirm the historical public-profile rollout and applicable notice/consent
  handling, particularly enabled-by-default avatar/resource aggregation.
  Current documentation is not retrospective authorization.
- Privacy Notice v1.1, dated 19 December 2026, is verified live in all 17
  languages. Preserve its exact release evidence and earlier versions through
  the registered snapshots and Git history. Future substantive revisions need
  their own approval, publication dates and reviewed translations.
- Repository review does not certify live processors, transfer arrangements,
  retention operations, individual Pool configuration, or every deployed
  service setting. Maintain the operator's separate operational inventory.

## Publications, research, and training

- Carry the credit-limit correction into a separately authorized next White
  Paper edition. Preserve current and archived source/PDF bytes in this pass.
- Keep simulation rolling-volume limits identified as a research profile,
  distinct from the deployed balance-based incoming threshold. Disclose
  omitted direct transfers before interpreting simulated inventory caps.
- The five English video scripts' holding-cap and Deposit explanations are
  corrected, and their regenerated DOCX exports match the complete Markdown
  text. Evidence: `video-scripts/review.2026-12-19.json`. Filming, publishing and
  translating the videos are separate future work.

## Release order

1. Commit, build and deploy the English software-reference updates.
2. Commit, build and deploy the reviewed English participant/Privacy updates.
3. Reconcile and validate documentation translations one language at a time.
4. Verify the App's localized deep links against the deployed revision.

The owner authorized the signed Git handoff on 19 December 2026. The previous
website revisions are verified live; this completion candidate has a separate
user-managed deployment. Further source-code or operational
changes outside the documentation correction require their own implementation
scope; the Markdown-only corrections above do not authorize them.
