# The tables' judge, which unrolls a table and scores it, is an OpenAI model (astabench/evals/arxivdigestables/task.py,
# score_tables). Its key goes to the harness alone.
[ -z "${OPENAI_API_KEY:-}" ] && [ -r "$KEYS/openai_judge_key" ] && { OPENAI_API_KEY=$(cat "$KEYS/openai_judge_key"); export OPENAI_API_KEY; }
