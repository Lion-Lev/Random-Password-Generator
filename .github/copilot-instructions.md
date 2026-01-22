<!-- Auto-generated guidance for AI coding agents. Edit only when project changes. -->
# Copilot instructions — PS 5 (small Python exercise)

Purpose
- Help AI coding agents become productive quickly in this repository: a single-script Python project.

Quick start (how maintainers run the project)
- Run the script: `python3 Main.py` (entrypoint: [Main.py](Main.py#L1-L3)).

Big picture
- This repository currently contains one script: [Main.py](Main.py#L1-L3). It reads a login from stdin and prints it. There are no services, packages, or CI configured.
- Expect work to be small, single-file edits. Avoid adding heavy frameworks without updating repository metadata (see "When adding dependencies").

What the agent should preserve
- Keep the existing stdin prompt and output semantics unless the user requests behavioral changes. The prompt text `input login: ` is the user-visible contract.
- Do not assume any virtual environment or packaging; changes must include new files (`requirements.txt`, `pyproject.toml`) if external deps are introduced.

Project-specific patterns & examples
- Entrypoint: `Main.py` — minimal interactive script. Example of current code:

  ```py
  login = input("input login: ")
  print("your login:", login)
  ```

- When adding new modules, follow a flat layout (top-level .py files) and keep imports simple (no package namespaces required for this repo size).

Builds, tests, and debugging
- No test framework or CI exists currently. If you add tests, prefer `pytest` and place tests under `tests/` (use `tests/test_*.py`).
- To run locally: use `python3` from the repo root. For debugging, run with an interactive debugger (e.g., `python3 -m pdb Main.py`).

Integration points & dependencies
- There are no external integrations in the current code. If you add integrations (APIs, DBs), add a short README entry and update `requirements.txt`.

When creating changes or PRs
- Keep changes minimal and focused to maintain the repo's intent (small exercises). If adding dependencies, include a `requirements.txt` and a short note in the PR description explaining why.
- Update this file (`.github/copilot-instructions.md`) when project structure or workflows change.

Where to look
- Primary file: [Main.py](Main.py#L1-L3).
- If you need more context, ask the repository owner for intended exercise goals before introducing structural changes.

If anything here is unclear, request clarification from the user before making assumptions.
