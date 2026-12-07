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

## Skills

| Skill | What it does |
| --- | --- |
| 🎞️ [`to-gif`](#to-gif) | Turns a technical concept into an animated LinkedIn infographic (GIF, MP4 and a post caption) that walks one real-world example row by row. |
| 🗺️ [`visualize-issue`](#visualize-issue) | Turns a GitHub or GitLab issue and its comments into a one-page visual brief: problem, solution, answers and open points. |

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

## Contributing

Bugs and ideas are welcome as issues; see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
