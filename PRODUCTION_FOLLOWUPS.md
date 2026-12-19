# Follow-ups outside the website correction

These are recommendations, not changes made to the App, Core, Protocol,
tracker/indexer, simulator, or video scripts. Source snapshots and website
decisions are recorded in [the production audit](PRODUCTION_ALIGNMENT_AUDIT.md).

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
  URL exists. The docs expose an English-update notice while it is pending.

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
- Update tracker/indexer explanatory comments and data guides as needed.
  Recognized-contract coverage is not detection of every arbitrary asset.

## Protocol

- Qualify `Limiter`/`ILimiter`/`SwapPool` documentation and historical invariant
  comments: thresholds are enforced by checked callers, not token-wide receipt.
- Keep executable logic, admission policy, ABI and arithmetic unchanged.
- Identify or add focused characterization tests for a plain-token direct
  receipt above the limit, checked refusal, no reciprocal output/Pool Deposit
  from the direct send, and a valid reverse exchange restoring headroom.

## Operator and legal follow-up

- Confirm the historical public-profile rollout and applicable notice/consent
  handling, particularly enabled-by-default avatar/resource aggregation.
  Current documentation is not retrospective authorization.
- Publish Privacy Notice v1.1 on its actual release date. If later than
  19 December 2026, move publication/effective dates together and update its
  English review hash. Preserve the earlier notice through Git history.
- Repository review does not certify live processors, transfer arrangements,
  retention operations, individual Pool configuration, or every deployed
  service setting. Maintain the operator's separate operational inventory.

## Publications, research, and training

- Carry the credit-limit correction into a separately authorized next White
  Paper edition. Preserve current and archived source/PDF bytes in this pass.
- Keep simulation rolling-volume limits identified as a research profile,
  distinct from the deployed balance-based incoming threshold. Disclose
  omitted direct transfers before interpreting simulated inventory caps.
- Correct the five English video scripts' absolute holding-cap language and
  Deposit explanations, then regenerate matching DOCX files. This pass leaves
  all scripts and exports unchanged, as selected.

## Release order

1. Commit, build and deploy the English software-reference updates.
2. Commit, build and deploy the reviewed English participant/Privacy updates.
3. Reconcile and validate documentation translations one language at a time.
4. Verify the App's localized deep links against the deployed revision.

Commits, deployment, and changes outside the two documentation repositories
remain user-managed.
