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
| [`to-gif`](skills/to-gif) | Turns a technical concept into an animated LinkedIn infographic (GIF, MP4 and a post caption) that walks one real-world example row by row. |

### to-gif

Ask for it in plain words, or run `/to-gif <concept>`, e.g. `/to-gif token bucket rate limiting`.

![to-gif example: a circuit breaker opening as a payment provider fails](assets/to-gif-circuit-breaker.gif)

It writes `~/linkedin-gifs/<topic>/` with the page, `<topic>.gif`, `<topic>.mp4` and a still of the final frame, and gives you the caption to paste.

Needs:

- [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg`)
- Google Chrome or Chromium (or set `CHROME_PATH`)
- Node.js 18+ (the first build installs `playwright-core` into the skill's `scripts/` folder)
