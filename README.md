# Mohnish Shende — research website

Source for [mohnish.ink](https://mohnish.ink): an independent archive of preprints, working papers, drafts, essays, and educational notes in cybersecurity, OSINT, intelligence analysis, and interdisciplinary research.

**Status: published by the owner.** Approved for public publication on 25 November 2026. Nothing here is a peer-reviewed publication. Each work carries its own status label (for example, "SSRN working paper; peer review not established"), which must be kept accurate.

## What is included

- Publication landing pages with original abstracts, bibliographic metadata, and direct links to the original PDFs.
- Essays, intelligence and OSINT notes, and an investigative brief.
- The Jekyll site built on [al-folio](https://github.com/alshedivat/al-folio) v1.2 (MIT licence, see `LICENSE`).

## Licensing

- **Software** (site code, templates, build scripts): open source under the MIT licence of the upstream al-folio project. See [LICENSE](LICENSE), [LICENSE-CODE.md](LICENSE-CODE.md), and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
- **Original research, essays, text, and illustrations**: all rights reserved. Publication does not grant a reuse licence. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- **Exceptions**: some SSRN works are recorded with Crossref as CC BY 4.0. Those works are identified on their own pages. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md) for details.
- **Third-party material** (quotations, references, bundled fonts and libraries) keeps its own rights and licences.

## Contact

[mohnish@mohnish.ink](mailto:mohnish@mohnish.ink)

## Building

The site is built with Jekyll (see [Gemfile](Gemfile)). Use `bin/build-site.py` to assemble a fresh production tree with an explicit HTTPS origin. Run `bin/build-site.py --help` for options. Raw Jekyll production builds are refused unless the source is an intact assembled release tree.

## Incremental publication

Works are added to the site in small, reviewed batches:

1. Each work is listed in `_data/publication_allowlist.json` with the SHA-256 hash of its source file.
2. The owner approves the work's status label, rights basis, and publication text.
3. `bin/build-site.py` assembles the tree. Hash or allowlist mismatches are rejected.
4. The Pages workflow runs only by manual trigger (`workflow_dispatch`) after owner approval.

Works that have not been approved are not included in the production tree; the build refuses any work without an explicit owner approval record.
