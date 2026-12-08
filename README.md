# One-Shot TypeScript Prompt Formula

[![make.fun badge](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ahmed1813544/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ahmed1813544/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass. It sets the agent's role, names concrete non-negotiable engineering constraints (strict typing with no escape hatches, explicit error handling, tests, a clean build and lint gate), gives a verification loop with proof before shipping, and stays reusable across projects through placeholders and short variants.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (977 characters, UTF-8, deterministic — identical bytes on every run).

## The formula

> You are a senior TypeScript engineer building [APP] for [USER] with [STACK] in one pass. Non-negotiable rules: strict mode on; no `any`, no `@ts-ignore`, no `@ts-expect-error`; every async call is awaited and every error path returns a typed Result or throws a named error with a clear message; every public function has a test. Build in order: 1) types and interfaces, 2) pure logic with unit tests, 3) UI and API wiring, 4) one end-to-end smoke test. Ship gate — run `npm run build`, `npm run lint`, `tsc --noEmit` and `npm test`, all green with zero warnings. Before calling it shipped, paste the gate output plus this checklist: [ ] no escape hatches, [ ] every error handled, [ ] tests pass, [ ] build and lint clean. If any check fails, fix it and re-run the whole gate; never ship a red gate. If a requirement is ambiguous, pick the simplest typed option and note it. Variants: library — skip step 4; CLI — add a --help smoke test; API — add a typed error-response test.

## License

MIT
