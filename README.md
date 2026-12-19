# Project workflows

Client-facing workflow pages, one folder per project. Served at https://docs.ralphnadela.com (self-hosted, see `CLAUDE.md`).

| Project     | Page                                                                                       |
| ----------- | ------------------------------------------------------------------------------------------ |
| Daloy       | [Daloy module split](https://docs.ralphnadela.com/daloy/module-split/)                     |
| Daloy       | [Parallel module loops](https://docs.ralphnadela.com/daloy/parallel-module-loops/)         |
| Egg Booking | [How the egg booking system works](https://docs.ralphnadela.com/egg-booking/how-it-works/) |
| Solea       | [Daloy for Solea Hotels](https://docs.ralphnadela.com/solea/proposal/)                     |
| Solea       | [Guest flow map](https://docs.ralphnadela.com/solea/guest-flow/)                           |

## Adding a doc

1. Put the page in `<project>/<doc-slug>/index.html`.
2. Add an entry to that project's `docs` in `catalog.js` (new project: add a new entry to `projects`).

The home page (`index.html`) renders from `catalog.js`: search, project filter (`#<project-id>` deep links), newest first.
