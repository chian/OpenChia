ACCEPTS = {"folder": "where the settings are, inside the run's working folder"}
REQUIRED = ("folder",)


def read_from_parent(message):
    return {"from_parent": {"settle": message["settle"], "for": message["for"]}, **message["given"]}
