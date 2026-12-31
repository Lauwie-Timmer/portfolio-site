# docs: everything behind the website

This folder holds the source material for the portfolio. It is not part of the website build: nothing in here is published unless you copy it into `src/` or `public/`.

## Folders

| Folder | What is in it | In git? |
|---|---|---|
| `projects/NN-name/notes.md` | One notes file per project: context, role, team, methods, result, what I liked. Fill in everything marked **TO FILL**. These notes become the case study pages in `src/content/projects/`. | Yes |
| `projects/01-bsc-thesis/code`, `plots` | My own thesis code and the turn-fraction plots | Yes |
| `resume/notes.md` | Material for the Resume and the home (About) page | Yes |
| `profdev/` | ProfDev plan, AI-use log and hours log for the reflection report | Yes |
| `private/` | Group reports and group code, the thesis draft, ProfDev documents and course material | **No** (see `.gitignore`) |
| `checklist.md` | Status overview of all projects (copy of the Drive checklist) | Yes |

## Why `private/` is kept out of git

GitHub Pages only works with a public repository on a free account. These files should not be public:
- **Group work:** ask teammates before publishing their reports or code.
- **Thesis draft:** publish the final version, not a draft.
- **ProfDev course material:** owned by the university.

`docs/private/` stays on this laptop only, so keep a backup (it is also in Google Drive under 07 ProfDev › Portfolio material).

## Workflow per project

1. Fill in `docs/projects/NN-name/notes.md`.
2. Copy the finished text into the matching `src/content/projects/<slug>.md`.
3. Put images in `public/images/projects/<slug>/` and set `cover` in the frontmatter.
4. Remove the item from the `todo` list in the frontmatter.
