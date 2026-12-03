# Dzongkha v1.00 — correction in progress

The public Dzongkha site is still the pinned v0.9 edition. Nothing in this
candidate has been promoted. English and the nine preceding language editions
are separately validated as v1.00.

The 174-unit candidate completely regenerates the paper landing page,
Executive Summary and legal/compliance chapter, alongside the new splash,
three guide introductions, reader context and archive. The original machine
candidate is retained for diagnosis, not publication.

Both MADLAD and the separate machine-local NLLB Dzongkha-to-English check
expose material errors. The initial independent diagnostic had 78 low-confidence units;
higher scores do not establish correctness. Known defects include:

- live service rendered as television broadcasting;
- copyright and third-party licence meaning reversed or corrupted;
- Issuers, Pool Stewards and technical control conflated;
- retirement incorrectly described as deleting balances/contracts/obligations;
- dates, protocol names and proposed/current distinctions corrupted;
- unrelated scripts and hallucinated phrases inserted into Tibetan prose.

Replace the affected text with curated, source-complete Dzongkha. Read every
unit against English, make the natural-language pass, then rerun the independent
back-translation and directly adjudicate all remaining discrepancies. Do not
promote this candidate or refresh review statuses simply to pass validation.

`templates.json` supports whole-page headings and table cells. Final review
uses the source-aligned renderer, not a line-only substitution. Formatting is
normalized before verification; code, URLs and technical identifiers stay exact.

The app working-tree catalog `../clc-app/packages/i18n/src/catalogs/dz/messages.po`
was also inspected. Its Want/Wants entries currently contain Arabic. Do not
copy these into Dzongkha docs. Use accurate Dzongkha meaning; app corrections
remain outside this repository's scope.

The cache and all model weights remain machine-local, outside Git. The public
Terms and policy sources remain frozen throughout this work.

## Curated replacement progress

All 174 units have now been replaced with source-complete curated text in
`corrections.json`. The `curate_*.py` files record its construction; the JSON
is authoritative. Refinements distinguish exchange assets/liquidity from travel
funds, standards from status, network oversight from telecom operation, monetary
volume from exchange rates, and retirement from withdrawals.

All seven candidate pages pass heading-level, literal-emphasis, placeholder and
inline-code checks. Final comparison uses both NLLB and MADLAD back-translations;
weak-model proper-name, date and negation errors must be checked against the
actual Dzongkha rather than accepted as English facts. Publication remains gated
on completed semantic review, PDF inspection and the full working-tree build.
