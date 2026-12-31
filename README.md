# portfolio-site

Personal portfolio and resume website of Laurens Timmer, built for ProfDev (Creative Technology minor, M2) and kept up to date afterwards. Static site built with [Astro](https://astro.build), hosted on GitHub Pages.

## Structure

```
portfolio-site/
├── src/
│   ├── content/projects/   one Markdown file per project = one case study page
│   ├── data/site.ts        name, links, photo, Upwork, form endpoint, resume PDF (fill in the empty values)
│   ├── data/about.ts       home page content: now/open-to lines, proof facts, services, timeline
│   ├── data/story.md       the three story paragraphs on the home page (plain text with links)
│   ├── data/resume.ts      education, experience, skills
│   ├── pages/              Home (= About), Projects, project pages, Resume, Contact, Privacy, 404
│   ├── components/         navigation, footer, project card, icons, tagline section
│   ├── layouts/Base.astro  shared page layout and meta tags
│   └── styles/global.css   colors, type scale, spacing, buttons
├── public/
│   ├── images/projects/    images per project
│   └── files/              downloads such as the resume PDF
├── docs/                   source material, not published (see docs/README.md)
│   ├── projects/           notes per project (fill in TO FILL)
│   ├── resume/             notes for Resume and the home page
│   ├── profdev/            portfolio plan, AI-use log, hours log
│   └── private/            group work, drafts, ProfDev documents (not in git)
└── .github/workflows/      automatic deploy to GitHub Pages
```

## Run it locally

Needs Node.js 22 or newer.

```bash
npm install
npm run dev        # http://localhost:4321, shows the TO FILL notes
npm run build      # builds the live version into dist/ (TO FILL notes hidden)
npm run preview    # serves dist/
```

## Add or update a project

1. Fill in `docs/projects/NN-name/notes.md`.
2. Edit `src/content/projects/<slug>.md`: the frontmatter holds the facts (role, team, methods, tools, cover), the text holds the story (question, approach, result, what I learned).
3. Images go in `public/images/projects/<slug>/`, referenced as `images/projects/<slug>/file.png` in `cover` and as `/images/projects/<slug>/file.png` inside the text.
4. Remove finished items from `todo`. Set `status: ready` when the page is done.

## Deploy

Every push to `main` builds and publishes the site with GitHub Actions. In the GitHub repository: Settings › Pages › Source: **GitHub Actions**.

Live at `https://lauwie-timmer.github.io/portfolio-site/` (until there is an own domain; then change `SITE_URL` and `BASE_PATH` in `.github/workflows/deploy.yml`).
