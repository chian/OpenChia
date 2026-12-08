ACCEPTS = {
    "folders": "the folders whose logs to look in, each a path from the run's working folder",
    "needs": "optional: what the parent needs back, as its code hands it, each {name, what, for}",
    "subject": "optional: what the failure must be about to count, as the parent holds it, each a text",
    "conditions": "optional: the conditions on what counts, as the parent holds them, each with its quoted_from_task",
    "situation": "optional: what the Episode is built around, as the parent hands it, each {name, kind, what, how, mark}",
}
REQUIRED = ("folders",)


def read_from_parent(message):
    return {"settle": message["settle"], "for": message["for"], **message["given"]}
