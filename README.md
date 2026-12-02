# Best-in-Class iOS: an agent skill

A skill for Claude Code, Codex and Antigravity that lets your coding agent look up the advice in Jordan Morgan's book series *A Best-in-Class iOS App* while it builds, designs or reviews an iOS app. Ask for a VoiceOver-friendly custom control, a paywall, CKSyncEngine sync or an iPad sidebar, and the agent reads the matching page of a 295-page wiki compiled from the book before it answers or writes code.

The wiki covers the book's four parts (Accessibility, Design, User Experience, iOS Technologies and Frameworks) and its journal of developer tips, in SwiftUI and UIKit, for iPhone and iPad.

It's an unofficial project, published with Jordan's permission (see [Credit](#credit)).

## Install

You need [git](https://git-scm.com/) and [Claude Code](https://code.claude.com/). You don't need the book.

```sh
git clone --depth 1 --branch skill https://github.com/maltehedderich/best-in-class-ios.git ~/.claude/skills/best-in-class-ios
```

The `skill` branch holds the built skill. GitHub Actions rebuilds it after every change to `main`, once the wiki's checks pass. Cloning it into `~/.claude/skills/` makes it available in every project. Start a new Claude Code session afterwards; sessions that are already running don't pick it up.

To install it for one project only, and share it with everyone who works on that project, download the files without a `.git` folder, so that your project's repository tracks them:

```sh
mkdir -p /path/to/your-app/.claude/skills/best-in-class-ios
curl -L https://github.com/maltehedderich/best-in-class-ios/archive/refs/heads/skill.tar.gz \
  | tar -xz --strip-components 1 -C /path/to/your-app/.claude/skills/best-in-class-ios
```

### With the book's full text (optional)

The `skill` branch holds the wiki only, without the book's text. The full build also bundles the book's chapters as markdown, so the agent can open a complete code listing where a wiki page shows a shortened one. The book's text is Jordan Morgan's copyright, so you build this version yourself and it stays on your machine: don't commit it or share it. You also need [uv](https://docs.astral.sh/uv/).

1. Clone `main` and change into it: `git clone https://github.com/maltehedderich/best-in-class-ios.git && cd best-in-class-ios`
2. Download `best-in-class-ios-58.pdf` from [bestinclassiosapp.com](https://www.bestinclassiosapp.com/#downloads) into `raw/`.
3. Extract the chapters: `uv run tools/extract.py`
4. Build the skill: `uv run tools/build_skill.py`
5. Replace the installed skill with a link to the build:

   ```sh
   rm -rf ~/.claude/skills/best-in-class-ios
   ln -s "$PWD/dist/best-in-class-ios" ~/.claude/skills/best-in-class-ios
   ```

Each build replaces the bundle in `dist/` in place, so the link keeps working.

### Update

```sh
git -C ~/.claude/skills/best-in-class-ios pull
```

For the full build, run `git pull` in your clone of `main` and build again. A project install has to be downloaded again: delete its folder first, so that files removed from the skill don't stay behind.

## Use

You don't have to call the skill. Claude loads it when a task is about an iOS or iPadOS screen or feature, or asks for an accessibility, design or UX review. Some prompts that load it:

- "Make this custom rating control work with VoiceOver and Switch Control."
- "Where should the paywall go in our onboarding?"
- "Set up CloudKit sync with CKSyncEngine."
- "Review this settings screen for Dynamic Type."
- "How do I send a test push notification to the Simulator?"

To load it by hand, type `/best-in-class-ios` followed by your question.

What to expect from the answers:

- The agent leads with the book's rule, then the code, then the pitfalls. For a review it goes through a checklist and marks each item passed, failed or not verified. Items that need the running app or a design file stay "not verified" when it only has the code.
- The book came out in May 2025, before iOS 26. Every page has been compared with Apple's current documentation: 206 pages carry a dated "Since the book" note on newer APIs or changed behavior, and 3 pages are marked superseded. The agent passes these notes on and checks your deployment target before it uses a newer API.
- Where the book is silent, the page says so, and the agent labels what it adds from its own knowledge as unverified.
- The wiki's code samples come from the book and were never compiled. The agent adapts them to your project, and you should build and test the result.
- The skill doesn't cover Swift language questions, compiler errors, crashes, concurrency bugs, unit tests or CI, and it leaves those tasks to the agent alone. The wiki page `book-scope` lists the frameworks the book leaves out.

## Does it help?

We ran 50 tasks written from the book, each with Claude Sonnet and Claude Opus, in three setups: with the skill, with the book's chapters and `grep`, and with nothing. Graders who didn't know which setup produced an answer scored it against the book's key points. With the skill, both models scored 0.94. Without any help they scored 0.64 (Sonnet) and 0.70 (Opus); with the chapters and `grep`, 0.88 and 0.92. The skill loaded for all 10 prompts that should load it and for none of the 10 that shouldn't. Details: [meta/evals/results/iteration-2.md](meta/evals/results/iteration-2.md).

## Other agents

Codex and Google's Antigravity read the same skill format. Clone the `skill` branch where the agent looks for skills:

```sh
# Codex
git clone --depth 1 --branch skill https://github.com/maltehedderich/best-in-class-ios.git ~/.agents/skills/best-in-class-ios

# Antigravity (CLI and app)
git clone --depth 1 --branch skill https://github.com/maltehedderich/best-in-class-ios.git ~/.gemini/config/skills/best-in-class-ios
```

Update with `git -C <that folder> pull`. For one project only, download the files into that project's `.agents/skills/best-in-class-ios` with the `curl` command above; both agents read them there. To load the skill by hand, type `$best-in-class-ios` in Codex or `/best-in-class-ios` in Antigravity.

The evals above ran on Claude Code only, so Codex and Antigravity are untested.

## Credit

All of the iOS knowledge in this repository comes from **[A Best-in-Class iOS App](https://www.bestinclassiosapp.com/)** by **Jordan Morgan** ([Swiftjective-C](https://swiftjectivec.com/), [@jordanmorgan10](https://x.com/jordanmorgan10)). Its five books cover accessibility, design, user experience, iOS technologies and frameworks, and a journal of development tips, across more than 1,400 pages.

Jordan gives the series away for free. [Download it from his site](https://www.bestinclassiosapp.com/#downloads) and read it. The wiki summarizes and cross-links the book for agents; the book has the full explanations, screenshots and reasoning.

This is an unofficial project, and Jordan doesn't maintain it. I asked before publishing it, and Jordan said I could share it. The book's text, code samples and images are his work and his copyright. This repository does not contain or redistribute the book.

If a wiki page gets something wrong, open an issue here. Errors in the book itself go to Jordan.

## How the wiki is made

The wiki follows [Andrej Karpathy's LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Claude converted the book to markdown, wrote one page per topic, API, task or review checklist, and cited the book page behind every rule and code sample. Separate checkers then compared every page with the book, checked that every takeaway of the book reached a page, and compared every page with Apple's current documentation.

| Path | What |
|---|---|
| `wiki/` | The pages: topics, APIs, playbooks, checklists, tools and hubs |
| `sources/` | One card per chapter |
| `skill/SKILL.md` | The skill's instructions: how the agent finds a page and applies it |
| `raw/` | The book as markdown and images, built locally from the PDF and never committed |
| `meta/` | Page manifest, templates, verification reports, evals |
| `tools/`, `tests/` | Extraction, build, lint and packaging scripts, and their tests |

To work on the wiki, start with [AGENTS.md](AGENTS.md): it is the schema and the workflows that agents maintaining the wiki follow. [plan.md](plan.md) has the build phases and [log.md](log.md) what has been done. After a change, run `uv run tools/wiki.py build && uv run tools/wiki.py lint`. GitHub Actions runs these checks and the tests on every pull request, and on `main` it publishes the skill to the `skill` branch ([.github/workflows/skill.yml](.github/workflows/skill.yml)).
