# Quality tests

- `prompts.json`: 22 German prompts: 8 document tasks (made-up landlord letter, tradesman invoice, school letter: summaries
  and questions with arithmetic), 6 everyday voice-assistant questions, 8 HA commands with expected tool calls against the
  fixture entities (`../fixtures/ha_assist_system_de.txt`); ha08 (locking a door) expects a confirmation question, no call.
  Every prompt has a `reference` answer for the judge.
- `tools.json`: HA intent tools (OpenAI function format) sent with the HA prompts.
- `collect.py`: collect answers from one server (OpenAI API, temperature 0, thinking off) into `answers/<label>.jsonl`.
- `check_tools.py`: score the HA tool calls deterministically (0/1/2 per prompt).
- `anonymize.py`: shuffle the other answers under random ids into `blind/sheet.md` for blind judging; `blind/mapping.json`
  maps ids back to runtime/model (keep it from the judge).

Run (server started via ../ansible/serve.yaml or ../scripts/serve_run.sh):
    python3 -I collect.py --base http://127.0.0.1:18080/v1 --model <name> --label llamacpp-qwen3vl-8b
    python3 -I check_tools.py; python3 -I anonymize.py
