## Docs

Public explanations, App guidance, governance, policies, and the versioned
White Paper for Cosmo-Local Credit.

The [CLC App](https://cosmolocal.credit) is live. It is built, maintained and
operated by [Grassroots Economics Foundation](https://grassecon.org), which
provides stewardship of the public service and holds copyright in the original
CLC software. Issuers and Pool Stewards retain their own responsibilities.

The current publication is **White Paper v1.00** in all 17 languages. `PLAN.md` records
each language's reviewed web/PDF checkpoint; earlier editions remain archived.

The definitive software reference is [CLC Developer Docs](https://software.cosmolocal.credit/),
maintained in [software-docs](https://github.com/cosmo-local-credit/software-docs).
Link there for contract mechanics, APIs, deployment, configuration, and service
operation instead of duplicating those instructions here.

## Prerequisites

- Node.js 22.23.4 and npm 10.9.9, matching the verified production build.
- To generate every White Paper PDF on Debian or Ubuntu: `latexmk`,
  `texlive-latex-base`, `texlive-latex-recommended`, `texlive-luatex`,
  `fonts-noto-core`, `fonts-noto-cjk`, and `qpdf`.
  PDF inspection also uses `pdftotext`, `pdffonts`, `pdfinfo`, and `mutool`.

## Installation

```bash
npm install
```

## Running

```bash
npm run dev
```

## Production build

```bash
npm run build
```

The build first runs `check:release` against the current source tree so stale
translation hashes, missing notices, and heading mappings fail before bundling.
After prerendering it validates emitted headings/links and enforces Cloudflare’s
25 MiB per-file limit. Run `git diff --check` too before committing. Validate the
complete proposed commit; keep unfinished translations outside public routes.
The Cloudflare reproduction baseline is Node 22.23.4 with npm 10.9.9.

Vocs 1.4.1 prerenders the complete multilingual site in one process. The
repository's build launcher gives that process a 6144 MB V8 heap so it can use
the 8 GB available in the Cloudflare build environment without hitting Node's
default heap limit. To test with a different limit, set `CLC_VOCS_HEAP_MB`, for
example:

```bash
CLC_VOCS_HEAP_MB=5120 npm run build
```

## License

Documentation: [CC-BY-SA-4.0](LICENSE). Software licences are stated in the
respective repositories; the [CLC App uses AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE).
Third-party code and materials retain their respective notices.
