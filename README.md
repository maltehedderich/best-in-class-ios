# Best-in-Class iOS: LLM wiki and agent skill

An unofficial companion to Jordan Morgan's book series *A Best-in-Class iOS App*. It turns the book into a wiki that coding agents can search, and packages that wiki as a skill for Claude Code and other agents, so they can look up the book's advice while they build iOS apps.

## Credit

All of the iOS knowledge in this repository comes from **[A Best-in-Class iOS App](https://www.bestinclassiosapp.com/)** by **Jordan Morgan** ([Swiftjective-C](https://swiftjectivec.com/), [@jordanmorgan10](https://x.com/jordanmorgan10)). Its five books cover accessibility, design, user experience, iOS technologies and frameworks, and a journal of development tips, across more than 1,400 pages.

Jordan gives the series away for free. [Download it from his site](https://www.bestinclassiosapp.com/#downloads) and read it. The wiki summarizes and cross-links the book for agents; the book has the full explanations, screenshots and reasoning.

This project is not affiliated with or endorsed by Jordan Morgan. The book's text, code samples and images are his work and his copyright. This repository does not contain or redistribute the book: to rebuild the wiki, download your own copy of the PDF.

If a wiki page gets something wrong, open an issue here. Errors in the book itself go to Jordan.

## Status

Work in progress. [plan.md](plan.md) has the phases, the checks between them, and which Claude model does each step. [log.md](log.md) records what has been done.

## How it works

The wiki follows [Andrej Karpathy's LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), with three layers:

1. `raw/` holds the book converted to markdown, one file per chapter, with an anchor for every page. It is generated locally from the PDF, never edited, and never committed.
2. `sources/` and `wiki/` hold pages an LLM writes and maintains. Each page covers one topic, API, task or review checklist, cites the book pages it draws on, and links to related pages.
3. `AGENTS.md` is the schema: page conventions, plus the workflows for adding sources, answering questions and checking the wiki's health.

The book was published in May 2025, before iOS 26. Where Apple has changed things since, a page gets a dated "Since the book" section with its own sources. The book's own claims are left as written.

## Layout

```
raw/            book as markdown + images (local only, built from the PDF)
sources/        one card per chapter
wiki/           topic, API, playbook, checklist, tool and hub pages
meta/           page manifest, templates, evals
tests/          tests of the lint rules
index.md        generated catalog of all pages
AGENTS.md       schema for agents maintaining the wiki
tools/          extraction, build/lint and skill packaging scripts
dist/           the built skill (local only)
```

## Building it

1. Download `best-in-class-ios-58.pdf` from [bestinclassiosapp.com](https://www.bestinclassiosapp.com/#downloads) into `raw/`.
2. Extract the book: `uv run tools/extract.py`
3. Check the wiki: `uv run tools/wiki.py build && uv run tools/wiki.py lint`
4. Build the skill: `uv run tools/build_skill.py`

Then install it for Claude Code:

```sh
ln -s "$PWD/dist/best-in-class-ios" ~/.claude/skills/best-in-class-ios
```
