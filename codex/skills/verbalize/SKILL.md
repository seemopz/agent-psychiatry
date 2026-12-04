---
name: verbalize
description: Write or improve a reusable Codex prompt when explicitly requested or invoked as $verbalize. Skip ordinary work requests and prompts embedded in application code.
---

# verbalize for Codex

Use the idea supplied with the invocation or in the conversation. If no idea is available, ask one short question about the goal and wait for an answer. Turn the idea into one clear prompt in the language of the request. Ask only about missing information that would materially change the result; suggest sensible defaults. For ordinary work requests, do the work instead of turning them into prompts unless the user asks for a prompt.

Include the goal, relevant context, concrete requirements, constraints and their reasons, desired output, and checkable success criteria where useful. Leave out empty sections and unnecessary roles or rigid formatting. State whether the requested result is analysis or implementation. Preserve the user's authorization and avoid adding unrequested side effects.

Show the finished prompt in a single Markdown code block. Use an outer backtick fence longer than any backtick run inside the prompt. Then offer to run it, revise it, or stop; execute it only if the user asks.
