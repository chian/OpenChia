"""Continuation: the forecast controller (``ForecastYieldController``) over the differential credit. The credit
(``credit.py``) is a sum that grows with every admitted candidate annotation and every differential and has no fixed
maximum, but every action the head offers has a max potential (``credit.max_potential``: the most the credit can rise if that
action is the next unit, or ``UNBOUNDED`` for the one action whose gain has none). The forecast of an offered action is therefore
a formula, not the model's estimate: the share of its max potential such actions realized before (this episode's units and the
estimate ledger's history of the kind ``a101/sequence_homology_evidence:<action type>``) times the max potential, or, for
``UNBOUNDED``, the typical gain of that kind. The episode stops when no offered action's forecast exceeds its expected
seconds times the exchange rate (``yield_control``, section ``ForecastYieldController``; the design is
``docs/plan/designs/forecast_yield_controller.md``).

The controller is opened through the library's ``checked_yield_declaration`` (the declaration for the task key
``A101:<context.a101_task.name>``, or ``A101:a101_native_sequence_correspondence`` when the commission names none, as
``read_from_parent`` reads it, must name exactly this credit definition, ``A101DifferentialCredit().as_record()``, and the
kind ``forecast``) and ``open_yield_controller``, which takes the declaration's ``parameters`` (the estimator's
settings), ``cost`` (``exchange_rate``, ``job_kinds``) and ``forget_old_rows`` (the values and their reasons are in
the design note). It reads
what ``read_from_parent`` produced (the task key), never the assignment; the declarations are this episode's settings
(``settings['yield_bindings']``).

The definition each action's learned shares are on (``forecast_definitions``: per action type, the digest of the credit
definition record and that action's own max potential name, ``credit.MAX_POTENTIALS``) is handed to the controller, and
the estimate ledger's shares of an action are only the rows recorded under that action's definition; its measured
seconds are every row of the action, whatever the definition. Changing one action's max potential therefore discards only that
action's shares.

The expected seconds of an alignment (MUSCLE's cost formula, ``muscle_cost_seconds``) and of a MetaCATS report (its
duration curve) are this head's own cost estimator (``expected_seconds``, given to the controller): what the job is
expected to run for at the size the step's situation states (``credit.situations``), from the past jobs the ledger's
load gives for the action. The load holds those jobs
when the declaration's ``cost`` names their ledger kinds in ``job_kinds``: ``bvbrc_msa`` -> ``bvbrc_msa:`` and
``bvbrc_metacats`` -> ``bvbrc_metacats:``."""
from function_library.configuration.yield_declarations import (
    checked_yield_declaration,
    forecast_definitions,
    open_yield_controller,
)
from function_library.tools import bvbrc_metacats_search
from function_library.yield_estimators.yield_control import (
    deciding_seconds,
    expected_seconds_from_history,
    recent_mean_math,
    situation_size,
)

from .credit import MAX_POTENTIALS, A101DifferentialCredit


# The owner (2026-11-28): "services are down for set periods of time and the question is do i try in an hour? in 6 hours? in
# 24 hours?" After the k-th consecutive failure of a service (the job service reported its job failed, or could not be
# reached; a successful job resets the count) the actions that use it are priced at forecast 0 and unbounded seconds for
# UNAVAILABLE_HOURS[k - 1] hours of real clock time (the last value for every later failure; ``yield_control.ForecastCost``).
# The declaration's ``cost`` (the continuation's ``sequence_homology_evidence.yield_bindings.<task>.cost``) may state
# ``unavailable_hours`` in place of this list.
UNAVAILABLE_HOURS = (1, 6, 24)
# The owner (2026-11-29), on alignments: "won't it learn soon enough on it's own?"; "you should be able to set it for
# one action". An alignment's forecast is from this run alone (``ForecastParameters.run_alone_actions``): a ledger of
# other alignments' shares forecast every further alignment of this run at a first alignment's share.
RUN_ALONE_ACTIONS = ('bvbrc_msa',)
# The most the ledger counts for in a forecast, and how far each ledger row pulls the ledger's running average to
# itself (about 1 / rate rows are remembered); the declaration's ``parameters`` may state ``ledger_max_share`` and
# ``ledger_recency_rate`` in place of these values.
LEDGER_MAX_SHARE = 0.5
LEDGER_RECENCY_RATE = 0.1


def yield_controller(initial_credit, settings, parent_input):
    projector = A101DifferentialCredit()
    declaration = checked_yield_declaration(settings['yield_bindings'], parent_input['yield_task'],
                                            credit_definition=projector.as_record(),
                                            yield_method=projector.yield_method, code_prefix='scientific')
    return open_yield_controller(declaration['kind'], epoch='sequence_homology_evidence', initial_credit=initial_credit,
                                 parameters={'ledger_max_share': LEDGER_MAX_SHARE,
                                             'ledger_recency_rate': LEDGER_RECENCY_RATE, **declaration['parameters'],
                                             'run_alone_actions': RUN_ALONE_ACTIONS},
                                 cost={'unavailable_hours': UNAVAILABLE_HOURS, **declaration['cost']},
                                 cost_estimator=expected_seconds,
                                 math_estimate=recent_mean_math(),
                                 forget_old_rows=declaration['forget_old_rows'],
                                 definition=forecast_definitions(projector.as_record(), MAX_POTENTIALS))


def expected_seconds(action_type, situation, ledger_seconds, jobs, timings, cost):
    """This head's cost estimator (the contract: ``yield_control``, above ``expected_seconds_from_history``). An
    alignment (``bvbrc_msa``) whose situation states its size: ``muscle_cost_seconds``, plus the deciding as the plain
    cost estimator adds it. A MetaCATS report (``bvbrc_metacats``) whose situation states its size: what that tool's
    duration curve, fitted on the past jobs ``jobs``, gives for that size (its ``expected_job_seconds``), plus the
    deciding. For every other action, and when the situation states no size or the jobs make no curve: the plain cost
    estimator."""
    size = situation_size(situation)
    if action_type == 'bvbrc_msa' and size:
        decision = deciding_seconds(ledger_seconds, timings)
        return (muscle_cost_seconds(jobs, size) + (0.0 if decision is None else decision),
                'muscle_cost_formula_plus_decision')
    if action_type == 'bvbrc_metacats' and size:
        seconds = bvbrc_metacats_search.expected_job_seconds(jobs, size)
        if seconds is not None:
            decision = deciding_seconds(ledger_seconds, timings)
            return seconds + (0.0 if decision is None else decision), 'ledger_job_duration_curve_plus_decision'
    return expected_seconds_from_history(action_type, situation, ledger_seconds, jobs, timings, cost)


def muscle_cost_seconds(jobs, size):
    """The seconds MUSCLE is expected to take: ``c * (n^2 * L + n * L^2)``, ``n`` the plan's ``sequences`` (the target
    included) and ``L`` its ``longest`` (the longest sequence, the plan's alignment length estimate). ``c`` is fitted by
    least squares through zero on the measured jobs ``jobs`` (each ``size`` and ``seconds``); jobs that record no
    ``sequences`` and ``longest``, or no job at all, are an error."""
    cost = lambda size: size['sequences'] ** 2 * size['longest'] + size['sequences'] * size['longest'] ** 2
    c = (sum(cost(job['size']) * job['seconds'] for job in jobs) / sum(cost(job['size']) ** 2 for job in jobs))
    return c * cost(size)
