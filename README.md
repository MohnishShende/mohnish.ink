# mohnish.ink

Independent multidisciplinary research and publication platform for Mohnish Shende, built with **Astro**, **Zod Content Collections**, and **Pagefind** static full-text search, deployed to GitHub Pages via a manual owner-approved `workflow_dispatch` release gate.

## Local Build & Verification

```bash
npm ci
npm run build
npm run verify
```

`npm run verify` runs `bin/verify-release.py`, enforcing fail-closed validation against `publication_manifest.json` on the built `dist/` artifact:
- Explicit work allowlist (`53` approved works) and exclusion enforcement (no held/private/NDA/third-party items in `dist/`, Pagefind, RSS, or sitemap).
- Byte-exact SHA-256 checksum verification for all `8` immutable approved PDF downloads (`public/assets/documents/*.pdf`) and enforcement of the HTML-only rule for *Coercion Over Culpability: The Case of Junko Ogata*.
- Strict CSP (`0` inline styles), zero broken internal links/anchors/assets, semantic `<h1>` hierarchy, canonical URLs, `robots.txt`, `/sitemap.xml`, `/publications.xml`, and semantic citation destination & return-link verification.

## Manual Deployment & Rollback

- **Deployment:** Trigger `.github/workflows/pages.yml` (**Approved Pages release**) manually via `workflow_dispatch` and approve the `github-pages` environment review gate. No automatic push deployment is enabled.
- **Rollback:** Dispatch **Approved Pages release** from the previous `main` commit (`3b34674`) or revert the merge commit on `main` and re-dispatch.
