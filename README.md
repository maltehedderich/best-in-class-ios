# Best-in-Class iOS: an agent skill

A skill for Claude Code, Codex and Antigravity that lets your coding agent look up the advice in Jordan Morgan's book series *A Best-in-Class iOS App* while it builds, designs or reviews an iOS app. Ask for a VoiceOver-friendly custom control, a paywall, CKSyncEngine sync or an iPad sidebar, and the agent reads the matching page of a 295-page wiki compiled from the book before it answers or writes code.

The wiki covers the book's four parts (Accessibility, Design, User Experience, iOS Technologies and Frameworks) and its journal of developer tips, in SwiftUI and UIKit, for iPhone and iPad.

It's an unofficial project, published with Jordan's permission (see [Credit](#credit)).

## Install

You don't need the book. The built skill lives in [`skills/best-in-class-ios`](skills/best-in-class-ios): the wiki without the book's text, rebuilt with every change to the wiki.

### Claude Code

In a Claude Code session:

```
/plugin install best-in-class-ios --marketplace maltehedderich/best-in-class-ios
```

This adds the repository as a plugin marketplace named `maltehedderich` and installs the skill for all your projects. Run `/reload-plugins` or start a new session to load it. Claude Code before 2.1.275 needs two steps: `/plugin marketplace add maltehedderich/best-in-class-ios`, then `/plugin install best-in-class-ios@maltehedderich`.

To update, run `claude plugin update best-in-class-ios@maltehedderich`, or turn on auto-update for the `maltehedderich` marketplace under **Marketplaces** in `/plugin`. Claude Code leaves it off for marketplaces outside Anthropic's.

To share the skill with everyone who works on a project, run this in the project and commit `.claude/settings.json`. The file names the marketplace and enables the plugin for everyone who trusts the project folder.

```sh
claude plugin marketplace add maltehedderich/best-in-class-ios --scope project
claude plugin install best-in-class-ios@maltehedderich --scope project
```

If you installed an earlier version by linking `dist/best-in-class-ios` into `~/.claude/skills/`, delete that link, or Claude Code loads the skill twice.

### Codex, Antigravity and other agents

With [Node.js](https://nodejs.org/):

```sh
npx skills add maltehedderich/best-in-class-ios      # for this project
npx skills add maltehedderich/best-in-class-ios -g   # for all your projects
```

The [skills CLI](https://skills.sh/) asks which agents to install the skill for, Claude Code among them. `npx skills update` updates it. To load the skill by hand, type `$best-in-class-ios` in Codex or `/best-in-class-ios` in Antigravity. The evals below ran on Claude Code only, so other agents are untested.

### Without a package manager

Download the skill's folder into the folder where your agent looks for skills:

```sh
mkdir -p ~/.claude/skills
curl -fsSL https://github.com/maltehedderich/best-in-class-ios/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components 2 -C ~/.claude/skills best-in-class-ios-main/skills/best-in-class-ios
```

For Codex, replace `~/.claude/skills` with `~/.agents/skills`; for Antigravity, with `~/.gemini/config/skills`. To share it through one project's repository, use the project's `.claude/skills` or `.agents/skills`. To update, delete the `best-in-class-ios` folder and run the command again, so that files removed from the skill don't stay behind.

### With the book's full text (optional)

The installs above hold the wiki only, without the book's text. The full build also bundles the book's chapters as markdown, so the agent can open a complete code listing where a wiki page shows a shortened one. The book's text is Jordan Morgan's copyright, so you build this version yourself and it stays on your machine: don't commit it or share it. You also need [uv](https://docs.astral.sh/uv/).

1. Clone the repository and change into it: `git clone https://github.com/maltehedderich/best-in-class-ios.git && cd best-in-class-ios`
2. Download `best-in-class-ios-58.pdf` from [bestinclassiosapp.com](https://www.bestinclassiosapp.com/#downloads) into `raw/`.
3. Extract the chapters: `uv run tools/extract.py`
4. Build the skill into `dist/best-in-class-ios`: `uv run tools/build_skill.py`
5. Remove any other install of the skill (`claude plugin uninstall best-in-class-ios@maltehedderich`, or delete its folder), then link the build:

   ```sh
   ln -s "$PWD/dist/best-in-class-ios" ~/.claude/skills/best-in-class-ios
   ```

To update, run `git pull` and build again. Each build replaces the bundle in `dist/` in place, so the link keeps working.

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

## Credit

All of the iOS knowledge in this repository comes from **[A Best-in-Class iOS App](https://www.bestinclassiosapp.com/)** by **Jordan Morgan** ([Swiftjective-C](https://swiftjectivec.com/), [@jordanmorgan10](https://x.com/jordanmorgan10)). Its five books cover accessibility, design, user experience, iOS technologies and frameworks, and a journal of development tips, across more than 1,400 pages.

Jordan gives the series away for free. [Download it from his site](https://www.bestinclassiosapp.com/#downloads) and read it. The wiki summarizes and cross-links the book for agents; the book has the full explanations, screenshots and reasoning.

This is an unofficial project, and Jordan doesn't maintain it. I asked before publishing it, and Jordan said I could share it. The book's text, code samples and images are his work and his copyright. This repository does not contain or redistribute the book.

If a wiki page gets something wrong, open an issue here. Errors in the book itself go to Jordan.

## License

The code in `tools/`, `tests/` and `.github/` is under the [MIT License](LICENSE). The wiki and the skill are not under an open source license: they're published with Jordan's permission, and the excerpts from the book they quote are his copyright. You may install the skill and use it for your own work; copying or redistributing the content otherwise needs permission. Details: [LICENSE](LICENSE).

## How the wiki is made

The wiki follows [Andrej Karpathy's LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Claude converted the book to markdown, wrote one page per topic, API, task or review checklist, and cited the book page behind every rule and code sample. Separate checkers then compared every page with the book, checked that every takeaway of the book reached a page, and compared every page with Apple's current documentation.

| Path | What |
|---|---|
| `wiki/` | The pages: topics, APIs, playbooks, checklists, tools and hubs |
| `sources/` | One card per chapter |
| `skill/SKILL.src.md` | The skill's instructions, copied into the built skill as `SKILL.md`: how the agent finds a page and applies it |
| `skills/best-in-class-ios/` | The built skill, without the book's text, that the installs above read. `uv run tools/wiki.py build` regenerates it |
| `.claude-plugin/` | The Claude Code marketplace that installs it |
| `raw/` | The book as markdown and images, built locally from the PDF and never committed |
| `meta/` | Page manifest, templates, verification reports, evals |
| `tools/`, `tests/` | Extraction, build, lint and packaging scripts, and their tests |

To work on the wiki, start with [AGENTS.md](AGENTS.md): it is the schema and the workflows that agents maintaining the wiki follow. [plan.md](plan.md) has the build phases and [log.md](log.md) what has been done. After a change, run `uv run tools/wiki.py build && uv run tools/wiki.py lint`. GitHub Actions runs them and the tests on every pull request and push to `main`, and fails when `build` would change a file ([.github/workflows/ci.yml](.github/workflows/ci.yml)).
