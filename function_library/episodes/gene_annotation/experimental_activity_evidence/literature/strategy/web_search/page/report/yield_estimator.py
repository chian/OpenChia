"""Continuation: the completion controller over the leaf's credit (the share of the asked fields the held records newly state, ``credit.credit``; reading a window
earns nothing by itself), target 1.0; it stops the Episode when the forecast of the credit still to come is at or below
its cost. Not the forecast controller: see chunk/yield_estimator.py. The owner's one more stopping condition: when no item remains on the leaf's input
list, stop. The list is the commissioned windows (``read_from_parent``'s ``windows``), each extraction consumes one, so
the Episode stops at the latest after the extraction of the last window (``ListBoundCompletionYieldController``: the
completion controller, unchanged, plus that condition)."""
from function_library.literature.literature_leaf_list_stop import ListBoundCompletionYieldController

TARGET = 1.0


def yield_controller(initial_credit, settings, parent_input):
    return ListBoundCompletionYieldController('report', initial_credit, settings['cost'], TARGET,
                                              settings['parameters'], items=len(parent_input['windows']))


def items_remaining(summary):
    """The texts still on the input list: a text leaves it when an extraction of it exists."""
    return len(summary['input_list'])
