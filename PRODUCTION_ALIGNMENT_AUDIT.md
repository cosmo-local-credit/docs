# Production documentation alignment audit

Review date: 19 December 2026. Status: English review checkpoint; translations have not been reconciled.

This is the preserved initial audit checkpoint. Subsequent translation,
publication, training and deployment evidence is recorded in [PLAN.md](PLAN.md)
and the dated review registries. Statements below about work not yet performed
describe that original checkpoint, not the current repository state.

## Evidence and limits

- Production App `master`: `a0d24a870cd16dd1f2601453fe503baa1e98d57d`.
- Production Core `master`: `3544fcbcc44211633e24d60510994beca9afbdac`.
- Protocol v1.1.0: `ce090fd3d5a7493c726fb939da39af15ef1c9d7c`.
- Starting docs: `2c5891ca337cf481e5dcaba3bc39e587ed20cf70`; software-docs: `40a5b7f83782c18f33320fddfbb61bc83081bcf2`.

The production refs were read from GitHub on the review date. A temporary Core checkout was used rather than modifying the user's Core checkout. The owner confirmed the new authentication/pricing features are deployed. Public website requests returned HTTP 403 from the review environment: this is source-backed verification, not an independent observation of every live screen, database setting, or Pool configuration. No transaction was submitted.

The review screened the complete available production histories: App history begins in May 2026; Core history begins in July 2024. Changes and reversals were grouped by product behavior, then checked against current code. Old custodial/Celo mechanisms remain historical context, not evidence of the current App. The former policy, routing, software-reference, and publication reviews remain evidence for their own source versions.

## Findings and decisions

| ID | Current behavior and evidence | Documentation decision |
| --- | --- | --- |
| PROD-001 | `protocol/src/SwapPool.sol`: `_swap` calls `_deposit`; `mustWithinLimit` compares actual balance plus requested input with the limit. | Credit limits govern incoming checked operations, not an absolute holding ceiling. Plain direct transfers can create above-limit holdings; incoming capacity then becomes zero. |
| PROD-002 | App mobile `pool-detail-page.tsx` and desktop `pool-main.tsx`: Deposit links to `/wallet/send/amount`; `send-voucher-relay.ts` builds token `transfer`. The retained builder for explicit `deposit()` is not this UI flow. | Explain current Deposit as a direct contribution without swap output. Deprecate “deposit limit” wording, retain the checked ABI accurately. |
| PROD-003 | Core router `quote.go` uses actual input balance and clamps remaining capacity; `internal/sub/router.go` handles token transfer signals. | Above-limit input blocks that direction, not every swap; eligible output remains possible. Do not claim transfer reconciliation is missing. |
| PROD-004 | App signup schemas and Core auth/profile/recipient handlers make email/phone optional and non-unique; recipient results exclude private contacts. | Remove mandatory-contact and phone-recipient claims. Optional account contacts do not waive an Issuer's published contact obligations. |
| PROD-005 | Core `auth.go`, `siwe_auth_handler.go`, and App `session-clock.ts`: two-hour inactivity sessions, separate Web/Admin cookies, foreground renewal, expected session IDs. | Explain sign-out and credential protection without promising global deletion, provider-passkey removal, or revocation of all independent copies. |
| PROD-006 | App Offer validation/display/order helpers and Core production `145f809` lineage: price is seller-entered text in the Voucher's current unit of account. | Separate Voucher value, Offer price, Pool exchange rate, and transferred amount. The optional order is a message, not automatic checkout arithmetic. |
| PROD-007 | `public-profiles/logic.ts`, Core `public_profile_handler.go`, and migration 085: enabled profile/avatar/selected resource defaults, per-field choices, signed-in details. Public profile activity was removed in November. | Replace the outdated private-profile-only account. Explain defaults, contacts/location access, identity lookup, and independent public resources. |
| PROD-008 | Core `voucher_holders_handler.go`, identity queries, and App holders components: current owner/Safe signers/authorized staff; geographic scope where applicable; indexed balances and permitted identity links. | Distinguish permissioned App holder lists from independently public chain balances. No general private contact directory. |
| PROD-009 | Regional moderation restored after a rollback and expanded across Vouchers, Pools, Wants, Catalogs, Posts; migration 090/091, handlers and tests. | Describe current review/staged edits/denials/trust scopes, not reverted or intermediate behavior. Offering visibility follows its Voucher. Approval does not establish endorsement. |
| PROD-010 | Production configuration enables messaging, Safe ownership, key rotation and ownership transfer. Messaging API enforces requests, blocks and reporting; Safe has proposal/confirmation/execution phases. | Describe these available workflows and their conditions. Preserve independent legal responsibility and catalog versus contract authority. |
| PROD-011 | Retirement handlers preview balances and require relevant acknowledgement; public profile and catalog lifecycle operations do not burn contracts. App replacement workflow notes unmoved assets and old Safe signers. | Clarify retirement, destruction, withdrawals, restoration, card replacement and history separately; do not promise a token-wide transfer freeze. |
| PROD-012 | The exact upstream OpenAPI JSON at Core `3544fcb` has 162 paths but omits some implemented holder, all-resource moderation and messaging routes. | Vendor the unchanged current snapshot. State omissions and document verified families with pinned code links; queue upstream synchronization. |
| PROD-013 | Older published paper glossary/KPIs describe absolute balance caps and limit utilization. | Preserve all published MD/TeX/PDF bytes; attach a dated current-reference clarification. Ratios can exceed 100%; zero-limit ratios are undefined. |

## Policy boundary

Privacy Notice v1.1 changes factual data/access descriptions and release metadata. Its lawful-basis table, rights, complaints, controller identity, retention criteria, liability allocation and substantive responsibilities are preserved. Terms, policy index, Data Protection and Child Safeguarding remain unchanged. No new counsel approval is asserted by this review.

The operator should separately review the historical public-profile rollout and any associated notice/consent obligations. Describing current defaults does not retrospectively authorize publication or certify operational compliance. Version 1.1 uses 19 December 2026 for the planned release; if production deployment occurs later, move its dates together and refresh the reviewed English hash before publication.

## Publication and translation boundaries

The production registry records exact current English hashes and exact preserved English predecessors. Pending locale hashes still identify their actual earlier English and translated sources. No localized page, translation manifest, historical review report, published paper, TeX, PDF, or video script has been promoted or rewritten. English revision links are marked as English; publication corrections are outside edition sources and excluded from print.

## English route coverage

| Route | Disposition |
| --- | --- |
| `/introduction/concepts` | Production explanation revised |
| `/introduction/example` | Production explanation revised |
| `/introduction/getting-started` | Production explanation revised |
| `/introduction/history` | Reviewed; historical account retained |
| `/protocol/network` | Production explanation revised |
| `/protocol/overview` | Production explanation revised |
| `/protocol/smart-contracts` | Production explanation revised |
| `/governance/child-safeguarding` | Approved legal text preserved; no material correction required |
| `/governance/data-protection` | Approved legal text preserved; no material correction required |
| `/governance/mechanics` | Production explanation revised |
| `/governance/policies` | Approved legal text preserved; no material correction required |
| `/governance/privacy` | Factual revision 1.1; English review checkpoint |
| `/governance/terms` | Approved legal text preserved; no material correction required |
| `/white-paper/appendix-a-math-box` | Frozen edition; current clarification outside publication |
| `/white-paper/appendix-b-fee-waterfall` | Frozen edition; current clarification outside publication |
| `/white-paper/appendix-c-kpi-definitions` | Frozen edition; current clarification outside publication |
| `/white-paper/appendix-d-launch-parameters` | Frozen edition; current clarification outside publication |
| `/white-paper/appendix-e-worked-example` | Frozen edition; current clarification outside publication |
| `/white-paper/appendix-f-dataroom-checklist` | Frozen edition; current clarification outside publication |
| `/white-paper/archive` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-01-commitment-pooling-protocol-cpp-the-core-primitive` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-02-the-accounting-shift-from-assets-to-trust` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-03-velocity-of-settlement-why-liquidity-providers-should-care` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-04-reusable-forward-style-collateral` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-05-from-isolated-pools-to-a-federated-network` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-06-the-missing-piece-network-level-liquidity-governance` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-07-clc-stewardship-and-the-clc-token` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-08-technical-scope-growth` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-09-economics-for-lps` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-10-comprehensive-risk-framework` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-11-governance-mechanics` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-12-lp-term-sheet-non-binding-outline` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-13-jargon-plain-language-glossary` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-14-kpis-health-indicators` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-15-roadmap-indicative` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-16-values-evaluation-template-for-listings-liquidity-mandates` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-17-legal-compliance-note` | Frozen edition; current clarification outside publication |
| `/white-paper/chapter-18-conclusion` | Frozen edition; current clarification outside publication |
| `/white-paper/executive-summary` | Frozen edition; current clarification outside publication |
| `/white-paper` | Frozen edition; current clarification outside publication |

## Shared and repository material

The splash component, all 17 splash catalogs, carousel content, illustrations, historical statistics and source links were reviewed for this vocabulary change; no material current credit-limit claim required a splash edit. Navigation, shared controls and the existing legal/PDF destinations remain. The new source-owned notice is mounted without editing frozen edition content. Root README and historical ledgers remain context; `PLAN.md` and the localization guide describe the new workflow. Training scripts are inventoried in the separate follow-up list and remain byte-preserved.

## Verification checkpoint

Both actual trees passed their complete builds. The docs build uses production Node 22.23.4/npm 10.9.9; software-docs uses pinned pnpm 11.25.0 and Node 24. Existing English browser smoke passed 32 scenarios. Focused production smoke passed 96 page/locale/theme/viewport cases and 20 software destinations. All 16 focused policy checks validate the retained editions, including older Traditional Chinese, Filipino and Flemish sources; they are not claims that the new translations are complete. Final regression and whitespace checks are recorded in `PLAN.md`.
