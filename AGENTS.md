# Working in this repo

A collection of agent skills, installed with the skills.sh CLI (`npx skills@latest add vahidvdn/skills`).

- Each skill lives in `skills/<name>/` with a `SKILL.md` whose frontmatter `name` equals the folder name. Supporting files (scripts, examples) sit next to it; paths in `SKILL.md` are relative to that folder.
- Every skill has a row in the `README.md` table and its own section (icon, one-line pitch, install command, how to run, what it needs, an example image in `assets/`).
- Images for the README go in `assets/`, never inside a skill folder, so installs stay small.
- Add a line to `CHANGELOG.md` under **Unreleased** for each user-visible change.
- Examples use generic, made-up domains: no real companies, clients, colleagues or customer data.
- Check that the CLI still finds every skill: `npx skills@latest add . --list`.
- Commits: plain imperative messages, no gitmoji, one concern per commit.
