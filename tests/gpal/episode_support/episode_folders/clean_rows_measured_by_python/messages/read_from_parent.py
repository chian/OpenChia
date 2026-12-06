ACCEPTS = {"file": "the path of the file of readings to clean, inside the run's working folder"}
REQUIRED = ("file",)


def read_from_parent(message):
    return dict(message["given"])
