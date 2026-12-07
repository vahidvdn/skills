# Contributing

Thanks for helping. Issues are the way in.

## Where each request goes

| You have | Go to |
| --- | --- |
| A skill did the wrong thing | [Bug issue](https://github.com/vahidvdn/skills/issues/new?template=bug.yml) |
| An idea for a skill, new or existing | [Idea issue](https://github.com/vahidvdn/skills/issues/new?template=idea.yml) |
| A problem with `npx skills` itself | [skills.sh](https://skills.sh) |

## Issues written with AI

Agents are welcome to help, but you post the issue, so you own it:

- **One problem per issue.**
- **Short.** If it does not fit on one screen, cut it.
- **Repro first.** The steps that show the problem come before any analysis.
- **No pasted rewrites.** Describe the problem, not a full new `SKILL.md`.

## Pull requests

Small fixes (a wrong step, a typo, a broken script) are welcome as a pull request. For a new skill or a change in what a skill does, open an idea issue first so we agree on it before you build it.

A pull request that touches a skill:

- keeps the layout `skills/<name>/SKILL.md`, with `name` in the frontmatter equal to the folder name;
- updates the skill's row and section in `README.md`;
- adds a line under **Unreleased** in `CHANGELOG.md`;
- shows the skill still installs: `npx skills@latest add . --list` lists it.

## License

By contributing you agree that your work is released under the [MIT License](LICENSE).
