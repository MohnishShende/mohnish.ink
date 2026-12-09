# mohnish.ink

**Source for [mohnish.ink](https://mohnish.ink)**, the personal research archive of Mohnish Shende: preprints, working papers, essays, investigative notes and OSINT / intelligence analysis, built as a static Jekyll site.

The site is built around one rule: a work appears only when the owner has approved it. Every approved work is bound to the SHA-256 hash of its source file, and the build refuses anything that does not match.

> **Status.** Approved works are listed in [`_data/publication_allowlist.json`](_data/publication_allowlist.json), with the owner's approval record for each. Nothing here is peer-reviewed unless its own page says so. Each work carries its own status label, which must stay accurate.

---

## How a work reaches the site

```mermaid
flowchart LR
    A["Source file<br/>_research/**/*.md<br/>assets/documents/*.pdf"] --> B["Allowlist<br/>_data/publication_allowlist.json<br/>SHA-256 + owner records"]
    B --> C{"bin/build-site.py<br/>hash and approval checks"}
    C -- mismatch or missing approval --> X["Build refused"]
    C -- passes --> D["Release tree<br/>_release_manifest.json"]
    D --> E["Jekyll 4.4.1<br/>al_folio_core 1.0.15"]
    E --> F["Production site<br/>_site"]
    F --> G["GitHub Pages<br/>manual workflow_dispatch only"]
```

## Repository map

| Path | Contents |
| --- | --- |
| `_research/` | One Markdown file per work: essays, intelligence and OSINT notes, investigative research, publication records |
| `_pages/` | Top-level pages (home, about, publications, licensing, and so on) |
| `_layouts/`, `_includes/`, `_plugins/` | Templates, components and the publication-gate plugin |
| `_data/` | Allowlist, publication catalog, illustration and asset registries |
| `assets/documents/` | Approved PDFs, each checked by SHA-256 |
| `assets/identity/`, `assets/research/`, `assets/third-party/` | Site styling, portrait and illustrations, research figures, bundled libraries |
| `bin/` | `build-site.py` (release assembly and gates) and `check-publication-documents.rb` (document gate) |
| `_release_manifest.json` | SHA-256 manifest of every tracked release file |

Private working material is excluded by `.gitignore` and never tracked: the `Material/` corpus and the local `.work/` and `_review/` folders.

## Building

Requirements: Ruby 3.4 with Bundler, and Python 3.

```bash
# Install the locked gems
BUNDLE_FROZEN=true BUNDLE_PATH=vendor/bundle bundle install

# Local review build (relative URLs, for previewing on your machine)
python3 bin/build-site.py --mode local-review --destination /tmp/mohnish-review

# Preview it
python3 -m http.server 4000 --directory /tmp/mohnish-review --bind 127.0.0.1
```

A production tree needs an explicit HTTPS origin and a release tree that passes the manifest check:

```bash
python3 bin/build-site.py --mode production \
  --origin https://mohnish.ink --baseurl "" \
  --release-tree /tmp/mohnish-release --destination /tmp/mohnish-site
```

Run `python3 bin/build-site.py --help` for every option. Raw Jekyll production builds are refused unless the source is an intact release tree.

## Governance

```mermaid
flowchart TD
    W["Work proposed"] --> O{"Owner approval<br/>recorded in allowlist?"}
    O -- no --> H["Held: not in production tree"]
    O -- yes --> S{"Source SHA-256<br/>matches allowlist?"}
    S -- no --> R["Rejected by build"]
    S -- yes --> P{"PDF gate<br/>bin/check-publication-documents.rb"}
    P -- fails --> R
    P -- passes --> L["Included in release tree"]
    L --> M["Manifest resynced<br/>and verified"]
```

- Approval is per work. A work with no owner approval record is never built into the production tree.
- Changing an approved source file changes its hash, and the build refuses it until the owner re-approves.
- Publication approval is separate from deployment. The Pages workflow runs only by manual trigger.

## Licensing

- **Software** (site code, templates, build scripts): open source under the MIT licence of the upstream al-folio project. See [LICENSE](LICENSE), [LICENSE-CODE.md](LICENSE-CODE.md) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
- **Original research, essays, text and illustrations**: all rights reserved. Publication does not grant a reuse licence. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- **Exceptions**: some SSRN works are recorded with Crossref as CC BY 4.0. Those works are identified on their own pages. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- **Third-party material** (quotations, references, bundled fonts and libraries) keeps its own rights and licences.

## Contact

[mohnish@mohnish.ink](mailto:mohnish@mohnish.ink)
