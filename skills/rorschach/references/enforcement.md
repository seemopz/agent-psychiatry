# Checks

Two different things can break, and each needs its own check.

Package names, rules and versions change. Read the current README of a package before
configuring it, and ask before installing or downloading anything.

## 1. Is DESIGN.md itself valid?

`npx @google/design.md@<version> lint DESIGN.md` (pin the version) – broken token references,
section order, contrast of `components` color pairs. It does not read your code. Only errors make
it fail: low contrast is a warning, so read the output (in CI, fail on contrast warnings from its
JSON). `export` turns the tokens into Tailwind or DTCG (W3C design token) files; generate the code
tokens from DESIGN.md where possible, so there is one source. Check what the export does with
light and dark groups before relying on it.

## 2. Does the code use only the tokens?

Use existing linters. Do not write your own regex script while one of these fits.

| Stack | Check |
|---|---|
| Tailwind | Replace the default theme with the exported tokens so unused defaults do not exist, and lint classes with `eslint-plugin-better-tailwindcss` or `eslint-plugin-tailwindcss` (no unknown or arbitrary values). Restrict spacing steps in the linter: the theme alone may not. |
| Plain CSS, SCSS, CSS modules | Stylelint with `stylelint-declaration-strict-value` (colors, sizes, radius, shadows must be variables) |
| Component library | Map the tokens to the library's theme, then the matching row above for your own styles |
| SwiftUI | No equivalent of a theme restriction is known. Keep tokens in one file and add SwiftLint `custom_rules` for literal colors, font sizes and paddings. Expect false positives. |

Optional for web, on top: [Impeccable](https://github.com/pbakaus/impeccable)'s detector also
checks against DESIGN.md and can run as a hook. It runs outside model approval and writes to
Claude settings, so explain that before installing.

For accessibility in a running web app: `@axe-core/playwright`, once there are screens to test.

## Running them

A hook that runs a check before "done" is an agent setting: read the current hook docs, show the
change and ask first.

## What no check sees

Hierarchy, rhythm, whether a screen feels right, and whether the wording fits. After the first
real screen, look at it with the user at narrow and wide size and in each color mode.
