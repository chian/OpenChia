ACCEPTS = {
    "word": "the word to look for",
    "files": "the paths of the files to look in, inside the run's working folder",
}
REQUIRED = ("word", "files")


def read_from_parent(message):
    return dict(message["given"])
