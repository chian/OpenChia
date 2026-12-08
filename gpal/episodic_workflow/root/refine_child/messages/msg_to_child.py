"""The message a test run of the tuned Episode is sent: the one this Episode was given for it, unchanged, so the
test run is a run of that Episode as its parent runs it."""

import copy


def msg_to_child(child, summary, request):
    return copy.deepcopy(summary["given"]["message"])
