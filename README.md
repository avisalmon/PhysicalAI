# Physical AI — An Open Course

An open, public educational resource on **Physical AI**: the intersection of artificial intelligence with robotics, sensing, actuation, and the physical world.

> 🚧 Work in progress. See the [course plan](course/COURSE_PLAN.md) — a 5-lecture series for a mixed technical/management audience, delivered as web slides via GitHub Pages.

## 🌐 Live site

**https://avisalmon.github.io/PhysicalAI/**

| Lecture | Status | Slides | Notes |
|---|---|---|---|
| 1. What is Physical AI? From tokens to torque | ✅ Available | [open](https://avisalmon.github.io/PhysicalAI/course/lecture-1-what-is-physical-ai/) | [README](course/lecture-1-what-is-physical-ai/README.md) |
| 2. Sensing, perception, and world models | planned | | |
| 3. Decision and action: VLAs and robot foundation models | planned | | |
| 4. The data bottleneck | planned | | |
| 5. Compute, industry, and the road to 2030 | planned | | |

## Knowledge base — source of truth

Start with [`knowledge/README.md`](knowledge/README.md). Curated knowledge lives there; `references/` holds inputs, and course slides, syllabus, exercises and reports are derivatives.

## Repository layout

```
index.html                       Course landing page (GitHub Pages root)
course/COURSE_PLAN.md            Syllabus and lecture design
course/lecture-N-<slug>/         One folder per lecture: index.html (reveal.js deck) + README.md (speaker guide)
knowledge/                       Canonical curated knowledge and evidence
references/                      Public source material and reading list (inputs)
```

## Presenting

Decks are [reveal.js](https://revealjs.com/) pages — open in any browser, no build step.
`F` fullscreen · `S` speaker notes · `O` overview · `T` light / dark theme · `?` all shortcuts.
Embedded YouTube clips need an internet connection; images and charts are local.

## Publishing policy

This is a **public knowledge site**. All content is intended for open publication.

**No confidential, proprietary, or Intel-internal material, and no secrets of any kind, may ever be committed to this repository.** Working notes that are not for publication go in the gitignored `private/` folder only. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

TBD.
