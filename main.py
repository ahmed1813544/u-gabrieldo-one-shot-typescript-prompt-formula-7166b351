#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is a reusable prompt a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.
Deterministic: the same bytes are written on every run.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer building [APP] for [USER] "
    "with [STACK] in one pass. Non-negotiable rules: strict mode on; no `any`, no "
    "`@ts-ignore`, no `@ts-expect-error`; every async call is awaited "
    "and every error path returns a typed Result or throws a named "
    "error with a clear message; every public function has a "
    "test. Build in order: 1) types and interfaces, 2) pure logic "
    "with unit tests, 3) UI and API wiring, 4) one end-to-end smoke "
    "test. Ship gate — run `npm run build`, `npm run lint`, "
    "`tsc --noEmit` and `npm test`, all green with zero warnings. "
    "Before calling it shipped, paste the gate output plus this "
    "checklist: [ ] no escape hatches, [ ] every error handled, "
    "[ ] tests pass, [ ] build and lint clean. If any check fails, "
    "fix it and re-run the whole gate; never ship a red gate. If a "
    "requirement is ambiguous, pick the simplest typed option and "
    "note it. Variants: library — skip step 4; CLI — add a --help "
    "smoke test; API — add a typed error-response test."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
