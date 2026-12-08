ACCEPTS = {
    "word": "the word to look for",
    "files": "the paths of the files to look in, inside the run's working folder",
    "measure": (
        "optional: the name of the parent's measure of the share of the given files that hold the word; when given, "
        "that share is counted by a command and reported as the sheet of the library's count_out_of"
    ),
    "situation": "optional: what the Episode is built around, as the parent hands it, each {name, kind, what, how, mark}",
}
REQUIRED = ("word", "files")


def read_from_parent(message):
    return dict(message["given"])
