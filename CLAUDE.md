# Project workflows

Static, client-facing workflow pages for multiple projects, served at https://docs.ralphnadela.com. No build step, no dependencies.

## Hosting

- Served from ralphs-macbook-pro-2 (`ssh ralphnadela@ralphs-macbook-pro-2`, Tailscale): Caddy container in `~/prod/docs` serving the clone at `~/prod/docs/site`, behind the shared `mac-prod` Cloudflare Tunnel (`~/prod/edge`). Route: `docs.ralphnadela.com` → `http://docs-caddy:8080`.
- Publish: push to `main`, then `ssh ralphnadela@ralphs-macbook-pro-2 'git -C ~/prod/docs/site pull --ff-only'`. Served live, no restart.
- Caddy hides `.git`, `CLAUDE.md`, `README.md` and sends `X-Robots-Tag: noindex, nofollow`.
- GitHub Pages serves the `gh-pages` branch: redirect stubs only, sending old `rnadela.github.io/project-workflows/<path>` links to the same path here. Don't put content there.

## Layout

- `<project>/<doc-slug>/index.html`: one self-contained page per document. Use relative links only.
- `catalog.js`: the only list of projects and documents. `index.html` renders from it. `hidden: true` on a project or doc hides it from the index (URL stays live). `technical: true` on a doc adds a "Technical only" tag.
- `index.html`: home page: project sidebar, search and one documents table (newest first), `#<project-id>` deep links. Don't hand-write rows here.
- `<project>/index.html`: optional. If present, it redirects to `../#<project-id>` (meta refresh + `location.replace`, see `agapay/index.html` in git history). Never maintain a second card list.
- `.nojekyll`: keep it, so GitHub Pages serves files as-is.
- `favicon.svg` (+ `favicon.png` 32px, `apple-touch-icon.png` 180px, rendered from it with `rsvg-convert`): site icon. Every page links all three in `<head>` (relative, with a version query, e.g. `../../favicon.svg?v=2`). Changing an icon file: bump `?v=` on every page, else Cloudflare serves the old icon for up to 4 hours.

## Adding a document

1. Put the page in `<project>/<doc-slug>/index.html` (kebab-case slug).
2. Add an entry to that project's `docs` in `catalog.js`: `title`, `path` (trailing slash), `type`, `updated` (YYYY-MM-DD), `summary` (one or two sentences, client-readable).
3. New project: add a `projects` entry with `id` (matches the folder name), `name`, `summary` and `docs`.
4. Reuse existing `type` labels where they fit: `Swimlane`, `Prototype`, `Flow map`.
5. Update the table in `README.md`.
6. When changing an existing document, bump its `updated` date.
7. Record its source artifact in `.claude/skills/ralph-update-docs/sources.json`. Pages are copies of claude.ai artifacts; the `ralph-update-docs` skill checks them for changes and publishes updates.

## Conventions

- Pages are client-facing. Use plain language and no internal jargon, and include `<meta name="robots" content="noindex, nofollow" />`.
- Home page palette: CSS variables in `index.html` (`--accent` #0b6e4f), with a dark-mode variant. New shared UI follows them.
- Before committing, run `npx prettier --write` on changed files.
- Commits use `docs(<project>): ...` for document pages and `feat:`/`fix:` for index or site changes.
- Check the page in a browser before committing (open `file://.../index.html`; `catalog.js` loads over `file://`).
