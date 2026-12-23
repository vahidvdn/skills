<img src="assets/skills-cover.jpg" alt="vahidvdn/skills: agent skills for Claude Code and other coding agents">

# Skills

Agent skills for Claude Code and other coding agents.

## Install

Pick the skills you want:

```sh
npx skills@latest add vahidvdn/skills
```

Or install one skill, user-wide:

```sh
npx skills@latest add vahidvdn/skills -s to-gif -g
```

Update later with `npx skills@latest update`.

To install a fixed version that won't change until you choose to, pin a release tag. Read the skill's `SKILL.md` and scripts at that tag first:

```sh
npx skills@latest add vahidvdn/skills@v1.0.0 -s to-gif
```

Releases are listed in the [changelog](CHANGELOG.md) and on [GitHub](https://github.com/vahidvdn/skills/releases).

## Skills

| Skill | What it does |
| --- | --- |
| 🎞️ [`to-gif`](#to-gif) | Turns a technical concept into an animated LinkedIn infographic (GIF, MP4 and a post caption) that walks one real-world example row by row. |
| 🖼️ [`to-jpeg`](#to-jpeg) | Designs a cover, banner or post image in a brand's own colours, fonts and logo, and renders it to a sharp JPEG, with variants to compare. |
| 🔥 [`to-jpeg-trend`](#to-jpeg-trend) | Researches this year's design trends on the web, picks one that fits, and builds the image in it with the `to-jpeg` pipeline. |
| 🗺️ [`visualize-issue`](#visualize-issue) | Turns a GitHub or GitLab issue and its comments into a one-page visual brief: problem, solution, answers and open points. |
| 🗓️ [`weekly-report`](#weekly-report) | Writes a short bullet list of last week's work from your Claude Code sessions and git commits. |
| 🌿 [`main-checkout`](#main-checkout) | Brings an agent's work from a git worktree over to your main checkout, so you can review it there. |

<br>

---

<h2 id="to-gif">🎞️ <code>to-gif</code></h2>

> **Explain a concept as an animated LinkedIn infographic.**<br>
> `npx skills@latest add vahidvdn/skills -s to-gif` · [source](skills/to-gif)

Ask for it in plain words, or run `/to-gif <concept>`, e.g. `/to-gif token bucket rate limiting`.

<img src="assets/to-gif-circuit-breaker.gif" alt="to-gif example: a circuit breaker opening as a payment provider fails" width="400">

It writes `~/linkedin-gifs/<topic>/` with the page, `<topic>.gif`, `<topic>.mp4` and a still of the final frame, and gives you the caption to paste.

Needs:

- [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg`)
- Google Chrome or Chromium (or set `CHROME_PATH`)
- Node.js 18+ (the first build installs `playwright-core` into the skill's `scripts/` folder)

<br>

---

<h2 id="to-jpeg">🖼️ <code>to-jpeg</code></h2>

> **Design a cover or banner image in a brand's own look.**<br>
> `npx skills@latest add vahidvdn/skills -s to-jpeg` · [source](skills/to-jpeg)

Ask for it in plain words, or run `/to-jpeg <what it's for>`, giving the brand's website and any photos, e.g. `/to-jpeg a job-ad cover for https://example.com/careers, use this photo in a pill shape`.

It reads the website's colours, fonts, logo and wording, writes the design as an HTML page in `~/covers/<topic>/`, and renders it with headless Chrome to a JPEG at the platform's size (1920×1080 unless you name one). Ask for options and it adds variants beside the first, plus a sheet showing them side by side. Each change you ask for edits the page and renders it again; earlier versions stay.

The cover at the top of this README was made with it, from the repo's own README instead of a website:

<img src="assets/skills-cover.jpg" alt="to-jpeg example: this repo's cover, a dark bento of the five skills next to the title Agent skills" width="600">

Needs:

- [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg`)
- Google Chrome or Chromium (or set `CHROME_PATH`)
- macOS 14+ only for cutting a person out of a photo (Apple's Vision framework, through `swift`)

<br>

---

<h2 id="to-jpeg-trend">🔥 <code>to-jpeg-trend</code></h2>

> **Design a cover or banner in this year's design trends.**<br>
> `npx skills@latest add vahidvdn/skills -s to-jpeg to-jpeg-trend` · [source](skills/to-jpeg-trend)

Ask for an image that looks current or "on trend", or run `/to-jpeg-trend <what it's for>`, e.g. `/to-jpeg-trend a launch banner for https://example.com, in a newer style than v1`.

It searches the web for the current year's design trends, names 3–5 directions with their sources, picks the one that fits the brief (and that earlier versions haven't used), then builds and renders the image exactly as `to-jpeg` does. The report says which trend it used and links the articles behind it.

Needs:

- the `to-jpeg` skill installed beside it, with its requirements
- a web search tool in your agent

<br>

---

<h2 id="visualize-issue">🗺️ <code>visualize-issue</code></h2>

> **See an issue, its decisions and its open points on one page.**<br>
> `npx skills@latest add vahidvdn/skills -s visualize-issue` · [source](skills/visualize-issue)

Run `/visualize-issue <number>` in the issue's repo, optionally naming whose comments are the decisions, e.g. `/visualize-issue 212, the comments from Maya`.

It reads the thread with `gh` or `glab`, writes `issue-<number>.html` (published as a claude.ai Artifact when that tool is available) and sums up the gaps it found in chat.

Example for a fictional issue ([example.html](skills/visualize-issue/example.html)):

<a href="assets/visualize-issue-example.png"><img src="assets/visualize-issue-example.png" alt="visualize-issue example: a one-page brief with Problem, Solution and Questions bands for a fictional shipping-speed issue" width="600"></a>

Needs `gh` (GitHub) or `glab` (GitLab), logged in.

<br>

---

<h2 id="weekly-report">🗓️ <code>weekly-report</code></h2>

> **Last week's work as a short bullet list, ready for a standup or status mail.**<br>
> `npx skills@latest add vahidvdn/skills -s weekly-report` · [source](skills/weekly-report)

Run `/weekly-report` for the previous Monday to Sunday, or name a range or scope, e.g. `/weekly-report 2026-11-23 to 2026-12-06, work only`.

It reads your Claude Code sessions (`~/.claude/projects/`) and your git commits in the repos those sessions touched, so analysis, research and reviews that closed no ticket still count. Nothing leaves your machine except what the agent itself sends to its model.

Example output:

```
- Fixed new customers landing on the wrong dashboard after sign-up (#583)
- Reported background job failures to Sentry as Issues (#450)
- Exported the legacy orders database and prototyped its import
- Reviewed feedback on the notification-service PR (#373)
```

Needs Claude Code (the skill reads its session logs), Python 3 and git.

<br>

---

<h2 id="main-checkout">🌿 <code>main-checkout</code></h2>

> **Review a worktree's work in your main checkout, without losing anything on either side.**<br>
> `npx skills@latest add vahidvdn/skills -s main-checkout` · [source](skills/main-checkout)

Run `/main-checkout` (or say "bring the changes to the main checkout") in a session whose agent worked in a git worktree.

It stashes whatever is in the main checkout (with a message saying why), hands over the worktree's branch when it has commits, and carries the uncommitted edits and new files across as a patch, so nothing unrelated gets reverted. Everything that was uncommitted stays uncommitted. It never commits, pushes or removes the worktree, and it reports any conflict instead of resolving it.

Example report:

```
Stashed:   stash@{0} "main-checkout: before bringing over feature/rate-limit"
           (src/config.ts, notes.md); get it back with git stash pop
Branch:    feature/rate-limit is now checked out in the main checkout
Commits:   a1b2c3d..e4f5a6b (3 commits)
Status:     M src/limiter.ts
           ?? src/limiter.test.ts
Conflicts: none
```

Needs git 2.31+.

<br>

---

## Contributing

Bugs and ideas are welcome as issues; see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
