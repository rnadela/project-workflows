# Project workflows

Client-facing workflow pages, one folder per project. Published with GitHub Pages.

| Project | Page                                                                                          |
| ------- | --------------------------------------------------------------------------------------------- |
| Agapay  | [Program workflow swimlane](https://rnadela.github.io/project-workflows/agapay/swimlane/)     |
| Agapay  | [Clickable workflow prototype](https://rnadela.github.io/project-workflows/agapay/prototype/) |
| Solea   | [Guest flow map](https://rnadela.github.io/project-workflows/solea/guest-flow/)               |

## Adding a doc

1. Put the page in `<project>/<doc-slug>/index.html`.
2. Add an entry to that project's `docs` in `catalog.js` (new project: add a new entry to `projects`).

The home page (`index.html`) renders from `catalog.js`: search, project filter (`#<project-id>` deep links), newest first.
