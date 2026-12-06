"""What the root Episode is given. It has no parent Episode: whoever starts the run hands it the task statement."""

ACCEPTS = {
    "task": "The task statement: what the work is to settle and what it is judged on, as written for the benchmark task.",
}

REQUIRED = ("task",)


def read_from_parent(message):
    """What the root was given: the task statement, as text."""
    return {"task": message["given"]["task"]}
