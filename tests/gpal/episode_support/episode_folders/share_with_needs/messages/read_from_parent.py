ACCEPTS = {
    "needs": "what the parent needs back, each {name, what, for, form} and claim for a number; the root's code gives it",
    "situation": "optional: what the Episode is built around, as the parent hands it, each {name, kind, what, how, mark}",
    "claims": "optional: the claims the parent counts, each {name, meaning, about, conditions}; the root's code gives it",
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
