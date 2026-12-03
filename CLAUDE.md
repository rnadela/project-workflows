# Project workflows

Static, client-facing workflow pages for multiple projects. Published with GitHub Pages from `main` (https://rnadela.github.io/project-workflows/). No build step, no dependencies.

## Layout

- `<project>/<doc-slug>/index.html`: one self-contained page per document. Use relative links only, since the site lives under `/project-workflows/`.
- `catalog.js`: the only list of projects and documents. `index.html` renders from it. `hidden: true` on a project or doc hides it from the index (URL stays live).
- `index.html`: home page with search, project filter chips and `#<project-id>` deep links. Don't hand-write cards here.
- `<project>/index.html`: optional. If present, it redirects to `../#<project-id>` (meta refresh + `location.replace`, see `agapay/index.html` in git history). Never maintain a second card list.
- `.nojekyll`: keep it, so GitHub Pages serves files as-is.

## Adding a document

1. Put the page in `<project>/<doc-slug>/index.html` (kebab-case slug).
2. Add an entry to that project's `docs` in `catalog.js`: `title`, `path` (trailing slash), `type`, `updated` (YYYY-MM-DD), `summary` (one or two sentences, client-readable).
3. New project: add a `projects` entry with `id` (matches the folder name), `name`, `summary` and `docs`.
4. Reuse existing `type` labels where they fit: `Swimlane`, `Prototype`, `Flow map`.
5. Update the table in `README.md`.
6. When changing an existing document, bump its `updated` date.

## Conventions

- Pages are client-facing. Use plain language and no internal jargon, and include `<meta name="robots" content="noindex, nofollow" />`.
- Home page palette: CSS variables in `index.html` (`--accent` #0b6e4f), with a dark-mode variant. New shared UI follows them.
- Before committing, run `npx prettier --write` on changed files.
- Commits use `docs(<project>): ...` for document pages and `feat:`/`fix:` for index or site changes.
- Check the page in a browser before committing (open `file://.../index.html`; `catalog.js` loads over `file://`).
