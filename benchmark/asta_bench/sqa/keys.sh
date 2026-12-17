# ScholarQA's judge is a Gemini model (astabench/evals/sqa/task.py, scorer_model). Its key goes to the harness alone.
[ -z "${GOOGLE_API_KEY:-}" ] && [ -r "$KEYS/google_judge_key" ] && { GOOGLE_API_KEY=$(cat "$KEYS/google_judge_key"); export GOOGLE_API_KEY; }
# Without it the harness's Google client asks an API version that does not know the judge model.
export GOOGLE_GENAI_API_VERSION=${GOOGLE_GENAI_API_VERSION:-v1beta}
