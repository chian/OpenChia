# The judge is a Claude model called through the anthropic package (astabench/evals/e2e_discovery/task.py). The
# locked anthropic 2.17.0 is one this harness (inspect_ai 0.3.203) cannot build a message with: its MessageParam is a
# union of types. 0.88.0 came out with it, and is put ahead of the locked one. The key goes to the harness alone.
[ -z "${ANTHROPIC_API_KEY:-}" ] && [ -r "$KEYS/anthropic_judge_key" ] && { ANTHROPIC_API_KEY=$(cat "$KEYS/anthropic_judge_key"); export ANTHROPIC_API_KEY; }
[ -d "$JUDGE_LIB/anthropic-0.88.0" ] && export PYTHONPATH=$JUDGE_LIB/anthropic-0.88.0${PYTHONPATH:+:$PYTHONPATH}
