ACCEPTS = {
    "folder": "the folder whose logs to look in, a path from the run's working folder",
    "subject": "optional: what the failure must be about to count, as the parent holds it, each a text",
    "conditions": "optional: the conditions on what counts, as the parent holds them, each with its quoted_from_task",
}
REQUIRED = ("folder",)


def read_from_parent(message):
    # What the parent needs settled and what it will do with it are kept: the task shows both to its model.
    return {"settle": message["settle"], "for": message["for"], **message["given"]}
