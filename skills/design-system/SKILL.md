---
name: design-system
description: Use when the user starts a new app or UI and wants to settle its look before coding, asks for a design system or DESIGN.md, or wants coding agents not to produce a generic "vibe-coded" interface in a new project – not for restyling an existing UI, building a single component, or slides and documents.
argument-hint: <what you are building>
---

# design-system

Settles how a product looks and reads with the user, before UI code exists, and leaves behind:

1. `DESIGN.md` at the project root – values and the reasons for them
2. a few lines in the agent instructions that point to it
3. checks: one for the file, run now, and one for the code, which follows once there is an app

Talk to the user in their language. Write files in English; UI texts keep the UI language.

"You pick" is a valid answer to a design question: state the pick and why it fits this product.
It never approves creating files, installing anything or the final DESIGN.md.

## 1. Look first

Read the repo: docs, package files, existing styles, assets. Do not ask what it already answers.
If it is unclear which folder the product lives in, ask.
If there is a finished UI to capture rather than a new one to design, say that this skill is for
the start of a project and stop.

## 2. Interview

Follow `references/questions.md`, rounds 1–3. Product questions are open, in chat. Choices use
`AskUserQuestion`: at most 4 per call, recommended option first and marked "(Recommended)"
(without that tool, ask the same as a numbered list).

If the user cannot answer a product question, write your guess down as an assumption, also in
DESIGN.md. Never invent references or brand values.

## 3. Show variants before writing anything

Build one throwaway HTML page outside the project (temporary folder) with 2–3 variants of the
**same** screen, the one seen most: realistic content, plus its error and empty state as separate
panels, in the chosen voice, color modes and fonts (actually loaded). Variants differ in type,
color, shape, density and depth – not only in accent color. Open it in a browser, or give the
path if you cannot, and say that you have not seen it rendered. Then ask round 4. Native app: say
that HTML only approximates it.

## 4. Choose each value for this product

For every choice ask: would this be the same for any other product? Then give the reason it
fits this one, or change it. Do not work from a list of banned looks – banning one default only
produces the next.

Keep the system small: only tokens the first screens use. Nested corners are concentric
(inner radius = outer radius minus padding); where padding is larger than the radius, the inner
radius is a free choice.

## 5. Write DESIGN.md

It follows Google's [DESIGN.md format](https://github.com/google-labs-code/design.md): tokens in
YAML front matter, reasons in `##` sections. The format is alpha, so read the current spec
(`docs/spec.md` in that repository, the raw file rather than a summary) before writing instead of
relying on memory.

| Record | Where |
|---|---|
| audience, main job, character, references | Overview |
| color roles and what the accent is for; light/dark rule | `colors`, Colors |
| families, roles, sizes, weights | `typography`, Typography |
| spacing steps, grid, breakpoints, density | `spacing`, Layout |
| shadows or borders, when each is used | Elevation & Depth |
| radius per level of hierarchy | `rounded`, Shapes |
| durations, easing, what moves, reduced motion | `motion`, Motion |
| tone, casing, button labels, empty/error/loading text, number and date formats | Voice & Content Strategy |
| components and their states (hover, focus, disabled, loading, error) | `components`, Components |
| platform, accessibility target, touch target size, icon set | own section "Platform & Accessibility" |
| positive rules and the few things to avoid, each with a reason | Do's and Don'ts |

The format has no tokens for shadows or focus, no state schema and no breakpoint values; put
those in the prose of the section named above. "Platform & Accessibility" goes last.

Two color modes: `colors.light` and `colors.dark` groups with the same names. Contrast is only
checked for `components` pairs, so list every text/background pair there, per mode
(`button-light`, `button-dark`). Do not invent components just to silence an unused-color
warning.

Show the file and wait for the user's OK; show it again if you change it afterwards.

## 6. Wire it up

Add to `AGENTS.md` if the project has one, else `CLAUDE.md` (ask before creating either):

```markdown
## UI
- Read DESIGN.md before changing anything visible. Use its tokens; no literal colors or sizes
  outside the theme file.
- A missing token or component: ask, then add it to DESIGN.md first.
- Run <the check commands> before saying UI work is done.
```

Instructions are a request, not a guarantee. Set up the checks from
`references/enforcement.md` (file: `@google/design.md` lint; code: the linter for the stack); ask
before installing or downloading anything. Pin the version you run. Prove the code check
works: add a deliberate violation, see it fail, remove it.

With no app yet, the code check cannot run. Do not scaffold one unasked: note the check as open
in `TODO.md` and name only commands that work today in the block above, plus the line "Code check
not set up yet: add it with the first UI code (see TODO.md)." Same if the user declines an install.

## 7. Report

Say what was decided, what is checked by a machine and what only by eye, and what was not run.
Suggest a commit message; never commit yourself.
