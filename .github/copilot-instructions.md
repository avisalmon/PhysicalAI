# Copilot instructions for this repository

## PUBLIC REPOSITORY — hard rule

This repository is **public** and is published as a public web page (GitHub Pages).

- **Never** write, copy, paraphrase, or reference Intel confidential / internal / proprietary information,
  internal hostnames or URLs, internal project codenames, or anything from Intel-internal sources.
- **Never** commit secrets: API keys, tokens, passwords, certificates, `.env` files, connection strings.
- Anything non-public must live **only** in the gitignored `private/` folder. Do not move, copy, or
  summarize content from `private/` into tracked files.
- Before committing, inspect `git status` and `git diff --cached` for anything that violates the above.
  If in doubt, stop and ask the user.

## Project

An open educational course about **Physical AI** (AI + robotics, sensing, actuation, embodiment).
Content is written for a general technical audience and should cite public sources only.

## Canonical knowledge workflow

Start with `knowledge/README.md`. Update canonical knowledge and evidence status before changing downstream slides, syllabus, exercises or reports. Keep supplied material in `references/` intact unless explicitly managing sources. Use stable ecosystem IDs. Distinguish concepts, calculations, reported claims, interpretations and open questions. Review affected outputs and links. All publication rules above still apply.

## Visual QA

Follow `course/VISUAL_QA.md` on every slide change. Render actual decks, inspect screenshots and rerun after fixes. Report blocked or pending checks; never claim an unperformed review.
