# Interview

Skip every question the repo or the user's request already answers. Ask a follow-up only if the
answer would change a value in DESIGN.md.

## Round 1 – product (open, in chat, no options)

Options would steer the answer, so ask in plain words, one message:

1. Who uses it, in what situation, and what do they do most often?
2. Name an app or site that feels right for this, and one that feels wrong. What exactly about each?
3. Is there anything fixed already: name, logo, colors, fonts, company rules? For a fixed color
   or font, ask for its exact value; if unknown, mark your stand-in as a placeholder.
4. Which two or three screens come first, and does anyone type something or sign in there?

## Round 2 – frame (`AskUserQuestion`)

5. **Platform:** web mobile-first / web desktop-first / iOS or macOS native / Android or cross-platform
6. **Stack:** options that fit the platform, including how styles are written (for example
   Tailwind, plain CSS, a component library, SwiftUI). This decides the code check; say that it
   also shapes the whole app, so an existing decision wins.
7. **Where and how long is it used:** quick glances on the go / long focused sessions /
   occasional visits. This decides density, type size and contrast.
8. **Color mode:** follow the system / light only / dark only

## Round 3 – behaviour and words (`AskUserQuestion`)

9. **Motion:** only feedback on actions (Recommended) / a few transitions between views /
   motion is part of the product's character
10. **Voice:** plain and factual / warm and personal / expert and dense
11. **UI language and address:** the language of this chat, informal / same, formal / English
12. **Accessibility target:** WCAG AA (Recommended) / stricter / platform defaults only

## Round 4 – look, then checks (after the variants, `AskUserQuestion`)

Do not ask for new hex values or fonts in the abstract. Show the variants (SKILL.md step 3) and
ask about what the user sees:

13. **Which variant**, and what would they take from another one?
14. **Density:** looser / as shown / tighter
15. **Corners and depth:** sharper or rounder; shadows, borders or neither
16. **Checks** (not about the look): which run where – on demand, in CI, as a hook (changes agent settings)
