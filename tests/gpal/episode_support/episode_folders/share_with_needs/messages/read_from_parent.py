ACCEPTS = {
    "needs": "what the parent needs back, each {name, what, for, form} and measure for a number; the root's code gives it",
    "situation": "optional: what the Episode is built around, as the parent hands it, each {name, kind, what, how, mark}",
    "measures": "optional: the measures the parent counts, each {name, meaning}; the root's code gives it",
    "subject": "optional: the words of the task statement that name the particular thing every result is about; the root's code gives it",
    "conditions": "optional: the conditions the task puts on what counts, each {name, quoted_from_task}; the root's code gives it",
    "word": "optional: the word to look for; needle when it is not given",
}
REQUIRED = ()


def read_from_parent(message):
    given = message["given"]
    return {
        "from_parent": {"settle": message["settle"], "for": message["for"]},
        "needs": list(given.get("needs") or []),
        "word": given.get("word") or "needle",
    }
