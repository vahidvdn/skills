---
name: to-jpeg-trend
description: Design a cover, banner, header or social image in the current year's design trends, researched on the web first, and render it to a sharp JPEG with the to-jpeg pipeline. Use when the user wants an image that looks current, "on trend", "modern", "using the latest design trends", or asks for another version in a newer style.
---

# To JPEG, on trend

The same pipeline as the `to-jpeg` skill, with one step in front: research what design looks like this year, then pick one trend direction and build the image in it. It needs the `to-jpeg` skill installed beside this one: read `../to-jpeg/SKILL.md` and its `TECHNIQUES.md` first; every step, page contract, script and naming rule there applies here. Scripts live in `../to-jpeg/scripts/`.

## 1. Research the trends first

Before writing any page, search the web for the current year's trends. Don't rely on memory, since trends move every year.

- Run two searches in one turn: one general (`graphic design trends <year>`) and one aimed at the brief (`<year> design trends typography layout <field, e.g. tech brand, event, hiring>`).
- Read the result summaries, and open one or two articles only when the summaries are thin.
- Write down 3–5 named directions with one line each, such as "tactile collage with grain and hand marks", "type as the whole design, oversized and heavy", "calm tech with frosted glass and a soft gradient", or "monospace and asymmetric grids".
- Treat trend blogs as directional, not proof. Prefer directions that several sources name.

Done when you can name the directions and the sources behind each.

## 2. Pick one direction per image

- Choose the direction that fits the brief and the audience. Say in one line why it fits.
- One image commits to one direction. Mixing three trends reads as noise.
- When there are earlier versions, pick a direction they haven't used. A new version must differ in layout and medium, not only in colour.
- Ground the trend in the content. A product image should show the product working, for example a real question and answer, not only describe it. Numbers should carry meaning: a fine, a loss or a risk gets warning colour and a mark (a marker loop or a stamp), so it never reads as revenue.

## 3. Build, render, look

Follow `to-jpeg` steps 2–5: write the page under `~/covers/<slug>/`, render it with `render.sh`, view the JPEG, and fix overflow, collisions, orphaned words in highlights and marks that cross text. Then compare versions with `compare.sh`.

## 4. Report

Report as `to-jpeg` does, and add:

- the direction you chose and the trend it comes from, in one line;
- anything on the image you wrote yourself that the user must confirm, such as facts, figures, "largest ever" claims or a sample answer;
- a **Sources** list of the trend articles you used, as markdown links.
