# The task's code makes an OpenAI client as it is imported (astabench/evals/paper_finder/paper_finder_utils.py,
# parse_result_model), so the task is not even loaded without the key, and its judge of relevance is an OpenAI model
# too (relevance.py, GRADER_MODEL_NAME). The key goes to the harness alone.
[ -z "${OPENAI_API_KEY:-}" ] && [ -r "$KEYS/openai_judge_key" ] && { OPENAI_API_KEY=$(cat "$KEYS/openai_judge_key"); export OPENAI_API_KEY; }
