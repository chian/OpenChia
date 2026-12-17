"""The Episode type: every episode is ``class X(EpisodeBinding)``, and inherits from nothing else.

An episode is written only as this class. Its ``EpisodeBindingDeclaration`` is generated from it by
``declaration(controller)``; a subclass supplies the members below, one group per file of its episode folder.
The class carries the system behaviour: request admission, the decision loop (the Episode's ``UnitSource``),
tool units and child commissions through ``Leaf`` and ``ChildEpisodeUnit``, the controller input of every
unit, and the result. The generic runner (``runner.py``) builds each Episode and gives it its recording
services (``BoundEpisode``); this type only calls them, and an episode's own files call none of them.

| Episode file | Members (signature) |
|---|---|
| ``goal.py`` | ``binding_path``, ``goal``, ``unit``, ``result`` (text) |
| ``task.py`` | ``child_slots`` ({slot: child binding path}), ``tools`` ({name: ``tool(arguments, ctx)``}), ``services`` (names), ``decide(summary, ctx)``, ``offered_actions(summary, ctx)`` -> the action types this decision offers, ``action(response, summary, records, ctx)``; optional ``resume_action(summary, records, ctx)`` (``OPTIONAL_MEMBERS``) |
| ``credit.py`` | ``credit(summary, records)`` -> finite number; ``max_potential(summary, records, action_type, arguments, ctx)`` -> ``UNBOUNDED`` or a finite number >= 0; optional ``best_arguments(summary, records, action_type, ctx)``, ``outcome_pending(summary, records, position)`` and ``situations(summary, records, action_type, arguments, ctx)`` (``OPTIONAL_MEMBERS``) |
| ``yield_estimator.py`` | ``yield_controller(initial_credit, settings, parent_input)`` -> a ``yield_control`` controller; optional ``items_remaining(summary)`` -> ``None`` or the number of items left on the episode's list (``OPTIONAL_MEMBERS``) |
| ``messages/read_from_parent.py`` | ``assignment_form``, ``read_from_parent(assignment, message)`` -> parent input |
| ``messages/msg_to_child.py`` | ``msg_to_child(slot, arguments, summary)`` -> ``ChildMessage(objective, message, assignment, selection)`` |
| ``messages/read_from_child.py`` | ``read_from_child(slot, result, summary, records)`` -> report |
| ``messages/internal_summary.py`` | ``internal_summary(view)`` -> summary |
| ``messages/final_to_parent.py`` | ``return_form`` (with the required fields ``credit`` and ``finding``), ``final_to_parent(summary, completion, selection)`` -> result |

A model can be asked anywhere in an episode: every function above, and any library function it calls, has the
Episode's own model as ``episode_model()`` (set by this type around every call it makes into an episode's code);
a tool has it also as ``ctx.model``. Nobody is handed a model.

``episode.py`` defines exactly one ``class X(EpisodeBinding)`` in a module named ``<package>.episode`` and assigns
each member from its file; each function, and each tool, must be a module-level function of the file named above
(``<package>.credit``, ``<package>.task``, ``<package>.messages.internal_summary``, ...). ``__init_subclass__``
(below) raises ``TypeError`` for everything else; ``BINDING_CONTRACT.md`` lists the checks.

The loop of one Episode:

1. ``read_from_parent(assignment, message)`` is the Episode's ``parent_input``. Before each unit the summary is
   ``internal_summary(view)``, a function of the ``method_loop.EpisodeView`` (its request, ``parent_input``,
   ``outcomes`` of its completed units, ``updates`` and ``child_reports``, ``units_consumed``,
   ``controller_state``, and ``records``, the read-only reader of the records it holds). The loop restores all of
   it on resume, so nothing is recalled by hand.
2. ``decide(summary, ctx)`` returns a ``ModelRequest`` (the model is asked through ``bound.model``) or an
   action; ``ctx`` is the read-only ``DecisionContext`` (settings, read handles of the declared services, the
   recorded clock of this decision, run identity). ``action(response, summary, records, ctx)`` turns a response
   into an action: the task is the decider, the step it names runs, and nothing judges or refuses the choice. When the
   answer cannot be made into a command at all, ``action`` itself asks the model for a valid form of the same command
   (a validity fix, never a judgement of the choice).
   An action is a ``ToolCall`` or a ``ChildCall`` and nothing else:
   the task always offers a unit and cannot end its Episode. A model answer that selects no unit cannot be made into
   a step: ``action`` fails with its error and the run fails.
3. ``ToolCall(name, arguments)`` runs ``tools[name](arguments, ctx)`` as one ``Leaf`` (``ctx`` a ``UnitContext``);
   its outcome is ``{'kind': 'tool', 'tool', 'arguments', 'outcome', 'produced'}``. ``ChildCall(slot, arguments)``
   commissions the child from ``msg_to_child`` as one ``ChildEpisodeUnit``; its outcome is ``{'kind': 'child',
   'slot', 'arguments', 'message', 'completion', 'result', 'report'}``. The message is made first: ``msg_to_child`` is
   given what the task's action carries and decides what the child is told; the unit's ``arguments``, which are
   priced (``max_potential``, ``situations``), recorded and journaled, are the task's with the fields of the message it
   built (``ChildMessage.message``) over them (``message`` is the ``ChildMessage`` as a
   record, ``result`` the child's admitted typed result, ``report`` what ``read_from_child`` made of it, called
   once). The unit's attempt is journaled before a tool runs or a child is built. A commission the child's forms
   do not admit, or that passes a record the Episode does not hold, raises and ends the run.
   The action types are the name of a ``ToolCall`` (``tool``), the slot of a ``ChildCall`` and ``reason`` where the
   episode's reasoning commit is a tool of that name: exactly the names a unit is recorded under. After ``decide``
   the system asks ``max_potential(summary, records, action_type, None, ctx)`` for every offered action type, the MOST
   the episode's credit can rise if that action is the next unit (over every arguments it can take now): a finite
   number >= 0, or ``UNBOUNDED``, which a ``max_potential`` returns deliberately for an action whose gain has no finite
   upper bound (there is no default: an episode answers for every action it offers). After ``action`` it asks again
   with the chosen action type and its arguments. ``max_potential`` is the episode's estimate of the most the credit
   could rise.
   The journal records, per unit, the offered max potentials, the chosen action's max potential
   and the rise. With the three older yield controllers nothing here changes what the model is shown or how the
   Episode stops. With a ``ForecastYieldController`` the max potentials are its input: the system gives it, with each
   unit's completion, the max potentials the next decision will offer, it adds the forecast of every offered action to
   the model's request under the key ``action_forecasts`` (one row per offered action: ``action_type``,
   ``max_potential`` (a number or
   ``'unbounded'``), ``forecast_gain`` and ``expected_seconds`` (numbers or ``'unknown'``) and ``worth`` (the forecast exceeds
   expected seconds x exchange rate, or is unknown); facts only, a task changes nothing for it; they inform the task,
   which decides, and nothing checks its choice against them), and it records the unit's forecast before the unit and its result after it in the
   estimate ledger (``episode_runtime.forecast_ledger``). A unit whose outcome is pending (the optional member
   ``outcome_pending``, below: its action started work, such as a job a child launched and returned parked, that a later
   unit of the same action finishes) is not an observation of its action: the controller learns no share and no unit
   seconds of its action from it, and its ledger row is resolved ``pending``, which no history reads. An Episode with a
   forecast controller and child slots must supply ``outcome_pending`` (a child can park): without it the unit's facts
   raise ``forecast_episode_with_children_must_supply_outcome_pending``; one without children has none to declare (a tool
   unit ends its work in the unit).
   Started work is finished (the owner, 2026-11-21: "the head must finish parked jobs"). The optional member ``task.py``
   ``resume_action(summary, records, ctx)`` returns ``None`` while the Episode holds no work it started and has not
   finished, else the unit that resumes it: ``{'action_type', 'arguments', 'due'}`` (the action type is a tool name or a
   child slot; ``arguments`` exactly those the episode's own ``action`` would make, e.g. a parked job's commission again
   with ``until`` extracted; ``due`` True once the work is expected to have ended). With a forecast controller: (a) each
   unit's facts carry ``must_continue`` (a resume is owed after the unit) and the controller does not stop while it is
   True; (b) while a resume is owed its action type must be offered (``episode_resume_not_offered``); when it is due it is
   the only action offered (the decision's offered actions and the facts' ``next_offered`` are narrowed to it); (c) the
   resume is taken by the system as the unit, without asking the model, when it is due, or when no offered action's
   forecast is worth its cost (where the Episode would otherwise have stopped): completing started work is not optional. Its
   forecast is still recorded in the ledger. Before the resume is due and while another action is worth its cost the
   model chooses as usual (the resume is an ordinary choice then). An Episode with a forecast controller and
   child slots must supply ``resume_action`` (``forecast_episode_with_children_must_supply_resume_action``); one whose
   controller is not a forecast controller may not (``resume_action_requires_a_forecast_controller``).
   Children in flight (the owner, 2026-12-03, on one protein to one arm: "the pipeline has the ability to launch and wait
   yes?"). The optional member ``task.py`` ``in_flight_slots`` names the child slots whose commissions run in flight
   (only an Episode with a forecast controller may name any: ``in_flight_slots_require_a_forecast_controller``). A
   commission of such a slot is a launch: the child is built and its loop starts in a task of its own
   (``ChildLaunchUnit``); the unit is complete at once, its outcome is ``{'kind': 'child_launched', 'key', 'slot',
   'arguments', 'message'}`` and it is pending (no observation of its action). The child works while its parent takes
   other units. The system owes the collection of every child in flight: (a) each unit's facts carry
   ``must_continue`` while one is in flight; (b) the collection is taken by the system as the unit, without asking the
   model: of a child whose loop has ended, at once, the earliest launched of those first (the owner's choice of
   2026-12-07, so that the forecast learns what such a commission earns while others are still offered: on a
   chromosome thousands are, and no return was ever collected); else of the earliest launched, when no resume of
   the Episode's own is taken and no offered action's forecast is worth its cost. It waits for the child's loop and
   is the commission's unit: its outcome
   is the ``{'kind': 'child', ...}`` of the launch's commission with the launch's ``'key'``, its forecast and ledger
   row are those of the slot with the launch's arguments (the slot need not be among the offered actions then), and
   its seconds are those the child was in flight. In a resumed run a child its record shows in flight is built again
   and run by the unit that collects it.
   Situations (the owner, 2026-11-25: "Yes, that is much better if you can cluster by situation"). The optional member
   ``credit.py`` ``situations(summary, records, action_type, arguments, ctx)`` (beside ``max_potential``, asked whenever
   ``max_potential`` is) says in which situation an action is taken: a situation is a list of names from general to specific
   (for a database search: the letters of the searched sequence, the database, the program). With ``arguments`` it
   returns a list holding the one situation of that action; with ``arguments`` ``None`` the situations the action
   could still be taken in now. With a forecast controller (``yield_control``, the section ``ForecastYieldController``)
   each unit's facts then carry ``situation`` (the unit's own, asked with its arguments before it ran) and
   ``next_situations`` (per action the next decision offers), the unit's ledger row records its situation, every
   forecast row carries ``situations`` (one entry per situation asked: ``situation``, ``forecast_gain``, ``worth``),
   which the model is shown in ``action_forecasts``. An
   offered action's forecast is the highest of its situations' forecasts, unknown if any is unknown; the
   ledger row is of the chosen arguments' one situation. An Episode that does not supply the member has the empty
   situation everywhere: nothing it records or computes carries a situation and nothing changes for it. One whose
   controller is not a forecast controller may not supply it (``situations_requires_a_forecast_controller``).
4. Each unit's controller input is ``{'credit': credit(internal_summary(view.with_unit(outcome)), records),
   'estimation_context': {'progress_time': bound.progress.receipt(position)}}``. The episode's yield controller
   observes it and alone decides whether the Episode stops: nothing else ends an Episode. The controller is built
   from ``credit`` of the summary before any unit; the system computes that credit when the Episode is first
   entered and records it, and builds the controller of an Episode that is entered again (resume) from the record,
   because such an Episode already holds what its recorded units produced. A value the model
   writes when it closes its work (a closing text, a report) is the outcome of a tool unit the episode declares
   for it; the summary holds it like every other outcome.
5. The result is ``final_to_parent(internal_summary(view of the closed record), completion, selection)`` with
   ``completion = {'ended_by', 'units_consumed', 'credit'}``: ``ended_by`` is ``'yield_stop'`` and ``credit`` is
   the Episode's credit as its controller last saw it (the credit it stopped on). Every result carries ``credit``
   and ``finding``: the class definition requires both as required fields of the episode's own ``return_form``.

A run's caller may step the entry Episode through this same loop (``EpisodeRun.next_decision`` and
``EpisodeRun.run_unit``, ``runner.py``): the first ``decide`` of step 2 without the model call, and a unit of step 3
whose action the caller names. Steps 1, 4 and 5 are unchanged.
"""
from __future__ import annotations

from collections.abc import Mapping
import contextvars
from dataclasses import dataclass, replace
import inspect
import math
import re
import sys
import time
from types import MappingProxyType

from . import (ChildEpisodeUnit, ChildLaunchUnit, ChildProjection, Commission, EpisodeBindingDeclaration,
               EpisodeChildSlot, EpisodeControllerBinding, EpisodeFunctionBinding, EpisodeGoal, EpisodeRef, EpisodeRequest,
               EpisodeTopologyRole, EpisodeView, Episode, JsonRecord, Leaf, RecordForm, ReportContract)
from .jsonvalue import closed_copy
from yield_control import (ADAPTIVE_THRESHOLD_VERSION, DEFAULT_EFFICIENCY_FRACTION, AccumulationYieldController,
                           BoundedQualityYieldController, CompletionYieldController, ForecastYieldController,
                           ForecastYieldState, LEDGER_STREAM, UNBOUNDED_TEXT)

_NAME = re.compile(r'^[a-z][a-z0-9_]*$')
_SEGMENT = r'[a-z][a-z0-9]*(?:_[a-z0-9]+)*'
_BINDING_PATH = re.compile('^' + _SEGMENT + '(?:/' + _SEGMENT + ')*$')
YIELD_CONTROLLERS = (AccumulationYieldController, BoundedQualityYieldController, CompletionYieldController,
                     ForecastYieldController)
# The one key under which the system adds the forecasts to the context of a decision's model request, when the
# Episode's yield controller is a ``ForecastYieldController``.
FORECASTS_KEY = 'action_forecasts'


class _Unbounded:
    def __repr__(self):
        return 'UNBOUNDED'


# What a ``max_potential`` returns, deliberately and for one action, when the credit that action can add has no finite
# upper bound. There is no default: a ``max_potential`` answers for every action its episode offers.
UNBOUNDED = _Unbounded()


_EPISODE_MODEL = contextvars.ContextVar('episode_model')


def episode_model():
    """The model of the Episode whose code is running. Every function of an episode, and any library function it
    calls, asks it directly: ``episode_model().ask(role, instructions, context, output_schema)`` in a plain function
    (an identical request is answered once for the Episode), ``await episode_model().complete(...)`` in a coroutine (a
    call of the unit in progress). Nobody is handed a model; outside an episode's code there is none."""
    try:
        return _EPISODE_MODEL.get()
    except LookupError:
        raise LookupError('episode_model_asked_outside_the_code_of_an_episode') from None


def _within(model, function, *arguments):
    """``function(*arguments)``, a function of an Episode, with that Episode's ``model`` as ``episode_model()``; the
    caller's own is back when it returns (a child's functions run between two calls of its parent's)."""
    token = _EPISODE_MODEL.set(model)
    try:
        return function(*arguments)
    finally:
        _EPISODE_MODEL.reset(token)


@dataclass(frozen=True)
class ModelRequest:
    """``decide`` asks the model."""
    role: str
    instructions: str
    context: Mapping
    output_schema: Mapping


@dataclass(frozen=True)
class ToolCall:
    """Run the episode's own tool ``name`` with ``arguments`` as one unit."""
    name: str
    arguments: Mapping


@dataclass(frozen=True)
class ChildCall:
    """Commission the child in ``slot`` as one unit; ``arguments``, what the task's action carries, go to
    ``msg_to_child``, which makes the message."""
    slot: str
    arguments: Mapping


@dataclass(frozen=True)
class ChildMessage:
    """What ``msg_to_child`` sends: the child's objective, its message and the assignment its form requires
    (its ``record_refs`` fields name the records passed in custody: exactly those records pass, and none of the
    records they name) and ``selection``: the optional fields of the child's own ``return_form``
    (``required=False``) this commission asks it to return. The child's result is admitted against the required
    fields (``credit`` and ``finding`` among them) plus the selected ones; nothing else can be requested."""
    objective: str
    message: Mapping
    assignment: Mapping
    selection: tuple


SUPPLIED_BY_FILE = MappingProxyType({
    'goal.py': ('binding_path', 'goal', 'unit', 'result'),
    'task.py': ('child_slots', 'tools', 'services', 'decide', 'offered_actions', 'action'),
    'credit.py': ('credit', 'max_potential'),
    'yield_estimator.py': ('yield_controller',),
    'messages/read_from_parent.py': ('assignment_form', 'read_from_parent'),
    'messages/msg_to_child.py': ('msg_to_child',),
    'messages/read_from_child.py': ('read_from_child',),
    'messages/internal_summary.py': ('internal_summary',),
    'messages/final_to_parent.py': ('return_form', 'final_to_parent'),
})
CHILD_MEMBERS = ('msg_to_child', 'read_from_child')
# The members an episode may supply: ``credit.py`` ``best_arguments(summary, records, action_type, ctx)`` returns the arguments of
# the action whose max potential is the one asked with ``arguments`` None (a dict), or None when no choice of arguments matters;
# ``credit.py`` ``outcome_pending(summary, records, position)`` (``summary`` after unit ``position``) returns ``True`` when
# that unit's outcome is pending (its action started work that a later unit of the same action finishes: a child that
# returned parked), else ``False``. An Episode with a forecast controller and child slots must supply it.
# ``task.py`` ``resume_action(summary, records, ctx)`` returns ``None`` or the unit that resumes work the Episode started and
# has not finished, ``{'action_type', 'arguments', 'due'}`` (module docstring, step 3). An Episode with a forecast controller
# and child slots must supply it.
# ``yield_estimator.py`` ``items_remaining(summary)`` (``summary`` after a unit) returns ``None`` while the episode's list
# is not settled (it is not built yet, or the episode owes a unit of its own), else the number of items left on the list
# (an integer >= 0). The number goes to the episode's yield controller with the unit
# (``estimation_context['items_remaining']``); an ``AccumulationYieldController`` stops at 0. The stop stays the yield
# controller's alone: this is the count of the list it stops on, for an episode whose list is not known at its start.
# ``credit.py`` ``situations(summary, records, action_type, arguments, ctx)`` returns the situations of an action, each a
# list of names from general to specific: with ``arguments`` exactly the one situation of that action, with ``arguments``
# None every situation the action could still be taken in now (module docstring, step 3). Only an Episode with a forecast
# controller may supply it; one that does not has the empty situation for every action.
# ``credit.py`` ``service_used(summary, records, action_type)`` returns the name of the service the action uses (a job
# service such as ``'bvbrc'``) or ``None``, and ``service_result(summary, records, position)`` (``summary`` after unit
# ``position``) returns ``None`` or ``{'service': name, 'failed': bool}``: the unit ended in a failure of that service (the
# service reported its job failed, or could not be reached) or in a success of it. An Episode with a forecast controller
# supplies both or neither; the controller keeps each service's consecutive failures and prices the actions that use an
# unavailable service (``yield_control.ForecastCost``).
# ``task.py`` ``in_flight_slots``: a tuple of the Episode's child slots whose commissions run in flight (module
# docstring, step 3).
OPTIONAL_MEMBERS = ('best_arguments', 'outcome_pending', 'resume_action', 'items_remaining', 'situations',
                    'service_used', 'service_result', 'in_flight_slots')
# The kind of the outcome of a unit that put a child in flight.
LAUNCHED = 'child_launched'
SUPPLIED = tuple(name for names in SUPPLIED_BY_FILE.values() for name in names)
# Each function member: the parameters it takes, and the module (below the episode package) that defines it.
SIGNATURES = MappingProxyType({
    'decide': ('summary', 'ctx'),
    'action': ('response', 'summary', 'records', 'ctx'),
    'credit': ('summary', 'records'),
    'max_potential': ('summary', 'records', 'action_type', 'arguments', 'ctx'),
    'best_arguments': ('summary', 'records', 'action_type', 'ctx'),
    'outcome_pending': ('summary', 'records', 'position'),
    'resume_action': ('summary', 'records', 'ctx'),
    'items_remaining': ('summary',),
    'service_used': ('summary', 'records', 'action_type'),
    'service_result': ('summary', 'records', 'position'),
    'situations': ('summary', 'records', 'action_type', 'arguments', 'ctx'),
    'offered_actions': ('summary', 'ctx'),
    'yield_controller': ('initial_credit', 'settings', 'parent_input'),
    'read_from_parent': ('assignment', 'message'),
    'msg_to_child': ('slot', 'arguments', 'summary'),
    'read_from_child': ('slot', 'result', 'summary', 'records'),
    'internal_summary': ('view',),
    'final_to_parent': ('summary', 'completion', 'selection'),
})
FILE_OF = MappingProxyType({
    'decide': 'task', 'action': 'task', 'offered_actions': 'task', 'credit': 'credit', 'max_potential': 'credit', 'best_arguments': 'credit', 'outcome_pending': 'credit', 'resume_action': 'task', 'yield_controller': 'yield_estimator', 'items_remaining': 'yield_estimator', 'situations': 'credit', 'service_used': 'credit', 'service_result': 'credit',
    'read_from_parent': 'messages.read_from_parent', 'msg_to_child': 'messages.msg_to_child',
    'read_from_child': 'messages.read_from_child', 'internal_summary': 'messages.internal_summary',
    'final_to_parent': 'messages.final_to_parent'})
TOOL_FILE = 'task'
REPORT_FIELD = 'report'
TOOL_PARAMETERS = ('arguments', 'ctx')
# The fields every episode's own ``return_form`` declares as required: every Episode returns them and no
# commission selects them. ``credit`` is a number; the content form of ``finding`` is the episode's own.
ALWAYS_RETURNED = ('credit', 'finding')
SYSTEM_MEMBERS = ('grain_name', 'declaration', 'parent_input', 'entry_request', 'build_controller', 'build_episode',
                  'restore_controller_input')
# The names Python itself puts into a class body.
PYTHON_CLASS_NAMES = ('__module__', '__qualname__', '__doc__', '__firstlineno__', '__static_attributes__')
# The one episode class each ``<package>.episode`` module has defined.
_EPISODE_OF_MODULE = {}
# Every class the definition check passed, with the members it checked (``checked_members``).
_CHECKED = {}


def controller_input_schema():
    """The JSON schema of every unit's controller input."""
    return {'type': 'object', 'additionalProperties': False, 'required': ['credit', 'estimation_context'],
            'properties': {'credit': {'type': 'number'},
                           'estimation_context': {'type': 'object', 'required': ['progress_time']}}}


def _function(name, role, function):
    return EpisodeFunctionBinding(name=name, library=function.__module__, function_id=function.__qualname__,
                                  interface='method_loop.episode_type.' + role,
                                  definition_id=function.__module__ + ':' + function.__qualname__)


def _closed(value, what):
    return closed_copy(value, what, TypeError)


def _credit(value, path):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise TypeError('episode_credit_must_be_a_finite_number:' + path + ':' + repr(value))
    return value


def _max_potential(value, path, action_type):
    """A max potential is ``UNBOUNDED`` or a finite number that is not below zero."""
    if value is UNBOUNDED:
        return value
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise TypeError('episode_max_potential_must_be_unbounded_or_a_finite_number_not_below_zero:'
                        + path + ':' + str(action_type) + ':' + repr(value))
    return value


def closing_credit(record, path):
    """The credit of a closed Episode: the cumulative credit its yield controller last saw."""
    return _credit(record.controller_state.current_credit, path)


def _parameters(function):
    """The parameter names of a plain function that takes only plain positional-or-keyword parameters."""
    parameters = inspect.signature(function).parameters.values()
    if any(parameter.kind is not inspect.Parameter.POSITIONAL_OR_KEYWORD or parameter.default is not parameter.empty
           for parameter in parameters):
        return None
    return tuple(parameter.name for parameter in parameters)


def _check_function(name, key, function, expected, parameters, *, may_be_async):
    """``function`` is a module-level function of the module ``expected`` with exactly ``parameters``."""
    what = name + ':' + key
    if not inspect.isfunction(function) or not function.__name__.isidentifier():
        raise TypeError('episode_member_must_be_a_plain_function:' + what)
    if inspect.isgeneratorfunction(function) or inspect.isasyncgenfunction(function):
        raise TypeError('episode_member_must_not_be_a_generator:' + what)
    if inspect.iscoroutinefunction(function) and not may_be_async:
        raise TypeError('episode_member_must_not_be_async:' + what)
    module = sys.modules.get(expected)
    if (function.__module__ != expected or module is None or function.__globals__ is not vars(module)
            or function.__closure__ is not None or function.__qualname__ != function.__name__):
        raise TypeError('episode_member_must_be_defined_in_its_own_file:' + what + ':' + str(function.__module__)
                        + ':' + expected)
    if _parameters(function) != parameters:
        raise TypeError('episode_member_parameters_must_be:' + what + ':' + ','.join(parameters))


def _check_functions(cls, name, own, package):
    for key in SIGNATURES:
        if (key in CHILD_MEMBERS or key in OPTIONAL_MEMBERS) and key not in own:
            continue
        _check_function(name, key, vars(cls)[key], package + '.' + FILE_OF[key], SIGNATURES[key],
                        may_be_async=False)
    for tool, function in vars(cls)['tools'].items():
        _check_function(name, 'tool.' + tool, function, package + '.' + TOOL_FILE, TOOL_PARAMETERS,
                        may_be_async=True)


def checked_members(cls):
    """Raise ``TypeError`` unless ``cls`` is an episode class whose definition was checked and whose bases and
    members are still the checked ones (``BindingRegistry`` asks before it registers an instance)."""
    checked = _CHECKED.get(cls)
    if checked is None or cls.__bases__ != (EpisodeBinding,):
        raise TypeError('episode_class_was_not_checked_at_its_definition:' + cls.__qualname__)
    now = {key: value for key, value in vars(cls).items() if key not in PYTHON_CLASS_NAMES}
    changed = sorted(key for key in set(checked) | set(now) if checked.get(key) is not now.get(key))
    if changed:
        raise TypeError('episode_class_changed_after_its_definition:' + cls.__qualname__ + ':'
                        + ','.join(changed))


class EpisodeBinding:
    """The Episode type every episode binding inherits from directly (see the module docstring)."""

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        name = cls.__qualname__
        if cls.__bases__ != (EpisodeBinding,):
            raise TypeError('episode_must_inherit_only_from_EpisodeBinding:' + name)
        if type(cls) is not type:
            raise TypeError('episode_must_not_have_a_metaclass:' + name + ':' + type(cls).__name__)
        hooks = sorted(key for key in vars(cls) if key.startswith('__') and key not in PYTHON_CLASS_NAMES)
        if hooks:
            raise TypeError('episode_defines_python_hooks:' + name + ':' + ','.join(hooks))
        own = {key for key in vars(cls) if key not in PYTHON_CLASS_NAMES}
        overridden = sorted(own & (set(SYSTEM_MEMBERS) | {key for key in vars(EpisodeBinding)
                                                           if not key.startswith('__')}))
        if overridden:
            raise TypeError('episode_overrides_system_members:' + name + ':' + ','.join(overridden))
        missing = [key for key in SUPPLIED if key not in CHILD_MEMBERS and key not in own]
        if missing:
            raise TypeError('episode_lacks_members:' + name + ':' + ','.join(missing))
        extra = sorted(own - set(SUPPLIED) - set(OPTIONAL_MEMBERS))
        if extra:
            raise TypeError('episode_members_outside_the_episode_files:' + name + ':' + ','.join(extra))
        for key in ('binding_path', 'goal', 'unit', 'result'):
            if type(vars(cls)[key]) is not str or not vars(cls)[key].strip():
                raise TypeError('episode_' + key + '_must_be_text:' + name)
        binding_path = vars(cls)['binding_path']
        if not _BINDING_PATH.fullmatch(binding_path):
            raise TypeError('episode_binding_path_must_be_lowercase_segments:' + name + ':' + binding_path)
        slots = vars(cls)['child_slots']
        if not isinstance(slots, Mapping):
            raise TypeError('episode_child_slots_must_be_a_mapping:' + name)
        if any(type(slot) is not str or not _NAME.fullmatch(slot) or type(child) is not str
               or not _BINDING_PATH.fullmatch(child) for slot, child in slots.items()):
            raise TypeError('episode_child_slots_must_map_slot_names_to_binding_paths:' + name)
        present = [key for key in CHILD_MEMBERS if key in own]
        if slots and len(present) != len(CHILD_MEMBERS):
            raise TypeError('episode_with_children_lacks_members:' + name + ':'
                            + ','.join(key for key in CHILD_MEMBERS if key not in own))
        if not slots and present:
            raise TypeError('episode_without_children_has_child_members:' + name + ':' + ','.join(present))
        flying = vars(cls).get('in_flight_slots', ())
        if (not isinstance(flying, tuple) or len(set(flying)) != len(flying)
                or any(slot not in slots for slot in flying)):
            raise TypeError('episode_in_flight_slots_must_be_a_tuple_of_distinct_child_slots:' + name)
        for key in ('assignment_form', 'return_form'):
            if not isinstance(vars(cls)[key], RecordForm):
                raise TypeError('episode_' + key + '_must_be_a_RecordForm:' + name)
        returned = vars(cls)['return_form'].fields
        absent = [key for key in ALWAYS_RETURNED if key not in returned or not returned[key].required]
        if absent:
            raise TypeError('episode_return_form_must_require:' + name + ':' + ','.join(absent))
        if returned['credit'].type != 'number':
            raise TypeError('episode_return_form_credit_must_be_a_number:' + name)
        tools = vars(cls)['tools']
        if not isinstance(tools, Mapping) or any(type(tool) is not str or not _NAME.fullmatch(tool)
                                                 for tool in tools):
            raise TypeError('episode_tools_must_map_tool_names_to_functions:' + name)
        services = vars(cls)['services']
        if (not isinstance(services, tuple) or len(set(services)) != len(services)
                or any(type(service) is not str or not _NAME.fullmatch(service) for service in services)):
            raise TypeError('episode_services_must_be_a_tuple_of_distinct_service_names:' + name)
        if not cls.__module__.endswith('.episode'):
            raise TypeError('episode_must_be_defined_in_its_episode_file:' + name + ':' + cls.__module__)
        package = cls.__module__[:-len('.episode')]
        if not ('.' + package).endswith('.' + binding_path.replace('/', '.')):
            raise TypeError('episode_binding_path_must_end_its_package_path:' + name + ':' + binding_path + ':'
                            + package)
        _check_functions(cls, name, own, package)
        first = _EPISODE_OF_MODULE.setdefault(cls.__module__, cls)
        if first is not cls:
            raise TypeError('episode_file_defines_two_episodes:' + cls.__module__ + ':' + first.__qualname__ + ','
                            + name)
        # The class keeps its own unchangeable copies: a later change of the file's mapping does not reach it.
        cls.tools = MappingProxyType(dict(tools))
        cls.child_slots = MappingProxyType(dict(slots))
        _CHECKED[cls] = {key: vars(cls)[key] for key in own}

    # -- system members --------------------------------------------------------------
    @property
    def grain_name(self):
        return self.binding_path.replace('/', '__')

    def _member(self, name):
        """A supplied function, called as a plain function of its file (never bound to the binding)."""
        return getattr(type(self), name)

    def declaration(self, controller):
        """This Episode type as ``EpisodeBindingDeclaration``; its progress and stopping text describe
        ``controller``, the yield controller the episode's ``yield_controller`` builds."""
        member = self._member
        progress, stopping = _controller_text(controller)
        if getattr(type(self), 'items_remaining', None) is not None:
            stopping += ITEMS_REMAINING_STOPPING_TEXT
        components = (_function('action', 'action', member('action')),
                      *(_function('tool.' + tool, 'tool', function) for tool, function in self.tools.items()))
        slots = tuple(EpisodeChildSlot(
            name=slot, accepted_interfaces=(child,),
            build_child=_function(slot + '.build_child', 'build_child', _SystemSource._child),
            prepare_request=_function(slot + '.prepare_request', 'msg_to_child', member('msg_to_child')),
            receive_result=_function(slot + '.receive_result', 'read_from_child', member('read_from_child')))
            for slot, child in self.child_slots.items())
        estimator = member('yield_controller')
        return EpisodeBindingDeclaration(
            grain_name=self.grain_name, interface=self.binding_path,
            topology_role=EpisodeTopologyRole.BRANCH if slots else EpisodeTopologyRole.LEAF,
            goal=self.goal, unit=self.unit, result=self.result, progress=progress, stopping=stopping,
            admit_request=_function('read_from_parent', 'read_from_parent', member('read_from_parent')),
            open_source=_function('decide', 'decide', member('decide')),
            controller=EpisodeControllerBinding(
                schema=_function('controller_input_schema', 'controller_input_schema', controller_input_schema),
                composer=_function('compose_controller_input', 'compose_controller_input',
                                   _SystemSource._controller_input),
                credit=_function('credit', 'credit', member('credit')),
                rarefaction=_function('yield_estimator', 'yield_controller', estimator),
                continuation=_function('continuation', 'yield_controller', estimator)),
            build_result=_function('final_to_parent', 'final_to_parent', member('final_to_parent')),
            components=components, child_slots=slots,
            internal_summary=_function('internal_summary', 'internal_summary', member('internal_summary')))

    def entry_request(self, entry_input, *, parent_goal):
        """Admit a caller's ``{'assignment', 'message', 'selection'}``; below a scoped ancestor the entry refines
        its goal."""
        if not isinstance(entry_input, Mapping) or set(entry_input) != {'assignment', 'message', 'selection'}:
            raise ValueError('entry_input_requires_exactly:assignment,message,selection')
        assignment = self.assignment_form.admit(entry_input['assignment'], 'entry_assignment:' + self.binding_path)
        if parent_goal is None:
            goal = EpisodeGoal.root(objective=self.goal, result_contract={'unit': self.unit, 'result': self.result})
            contract = None
        else:
            contract = _report_contract(self.goal)
            goal = EpisodeGoal.child(parent_goal, objective=self.goal, result_contract=contract.as_record())
        return Commission(EpisodeRequest(goal, JsonRecord(entry_input['message']), contract), assignment,
                          tuple(entry_input['selection']))

    def parent_input(self, assignment, request, model):
        """What the Episode's ``read_from_parent`` makes of its assignment: the only place an assignment is read.
        ``model``: the Episode's model, which exists before the rest of what the runner binds to it."""
        return _closed(_within(model, self._member('read_from_parent'), dict(assignment), request.message.as_record()),
                       'parent_input')

    def _summary(self, view, bound):
        return _closed(_within(bound.model, self._member('internal_summary'), view), 'summary')

    def _credit_of(self, summary, bound):
        return _credit(_within(bound.model, self._member('credit'), summary, bound.reader), self.binding_path)

    def build_controller(self, bound, settings):
        """The episode's yield controller over the credit of its summary before any unit. That credit is computed
        when the Episode is first entered and recorded (``bound.initial_credit``); an Episode that is entered
        again (a resumed run) holds what its recorded units produced, so its controller is built from the record
        and ``credit`` is not asked again."""
        def before_any_unit():
            view = EpisodeView(grain=bound.grain, key=bound.key, path=bound.path, units_consumed=0, updates=(),
                               controller_state=None, episode_ref=EpisodeRef(bound.run_id, bound.path),
                               request=bound.request, parent_input=bound.parent_input, outcomes=(),
                               records=bound.reader)
            return self._credit_of(self._summary(view, bound), bound)
        return _within(bound.model, self._member('yield_controller'), bound.initial_credit.recorded(before_any_unit),
                       settings, bound.parent_input)

    def build_episode(self, grain, bound, child_builders):
        source = _SystemSource(self, bound, child_builders)
        episode = Episode(grain, bound.key, source, bound.request, source.build_result,
                          parent_input=bound.parent_input, records=bound.reader)
        source.episode = episode
        return episode

    def restore_controller_input(self, record):
        return JsonRecord(record)


def _report_contract(objective):
    """The reporting contract the method loop requires of every child edge. It is derived, never authored: the
    parent's report is what ``read_from_child`` made of the child's admitted result."""
    return ReportContract(decision=objective, measurements={},
                          information={REPORT_FIELD: "what the parent's read_from_child made of the child's "
                                                     "admitted result"})


def _controller_text(controller):
    """Progress and stopping text for the yield controller an episode actually built."""
    if isinstance(controller, ForecastYieldController):
        return ('credit(summary) rises by what the chosen action earns, which its max potential estimates; each '
                'offered action is forecast from its max potential and what actions of its kind realized before',
                'stops when no offered action\'s forecast gain exceeds its expected seconds times the exchange rate '
                + repr(controller.exchange_rate))
    if isinstance(controller, AccumulationYieldController):
        return ('credit(summary) accumulates after each unit without a declared limit',
                _accumulation_stopping_text(controller))
    if isinstance(controller, BoundedQualityYieldController):
        return ('credit(summary) is a quality that cannot pass its declared maximum ' + repr(controller.maximum_credit),
                'stops when the forecast upper bound of further credit below that maximum is at or below its cost '
                + repr(controller.cost))
    if isinstance(controller, CompletionYieldController):
        return ('credit(summary) counts toward the commission\'s finite target ' + repr(controller.target),
                'stops when the forecast of the credit still to come before the target is at or below its cost '
                + repr(controller.cost))
    raise TypeError('episode_yield_controller_must_be_a_yield_control_controller:' + type(controller).__name__)


def _accumulation_stopping_text(controller):
    """The stop rule of an ``AccumulationYieldController`` (nano-graphrag's estimator controller), read from its own
    ``control`` and ``items``. It has no cost."""
    control = controller.control
    if control.threshold == ADAPTIVE_THRESHOLD_VERSION:
        gamma = ('the adaptive gamma, after each unit max(the one-result resolution, '
                 + repr(DEFAULT_EFFICIENCY_FRACTION) + ' x the median of the productive credits of the last '
                 + repr(control.window_size) + ' units)')
    else:
        gamma = 'the fixed gamma ' + repr(control.gamma)
    text = ('stops after ' + repr(control.streak_length) + ' flat units in a row: from ' + repr(control.window_size)
            + ' units attempted and ' + repr(control.subsample_size) + ' observed, a unit is flat when the upper bound '
            'of the expected next marginal hypervolume credit is at or below ' + gamma)
    if controller.items is not None:
        text += '; or when none of its ' + repr(controller.items) + ' input items remains (each unit uses one)'
    return text


ITEMS_REMAINING_STOPPING_TEXT = '; or when no item remains on its list (the episode counts its list after each unit)'


def _written(max_potential):
    """A max potential as the journal and the forecast controller write it: a number, or ``'unbounded'``."""
    return UNBOUNDED_TEXT if max_potential is UNBOUNDED else max_potential


def _refused(outcome):
    """Whether a tool's outcome is a failure that is not retryable (its ``retryable`` is at the top or in its ``feedback``)."""
    value = outcome.get('outcome')
    return (isinstance(value, Mapping) and value.get('status') == 'failed'
            and value.get('retryable', value.get('feedback', {}).get('retryable')) is False)


class _SystemSource:
    """The ``UnitSource`` of one Episode of an ``EpisodeBinding`` (see the module docstring)."""

    def __init__(self, binding, bound, child_builders):
        self._binding, self._bound, self._builders = binding, bound, child_builders
        self.episode = None
        # The children this process put in flight (module docstring, step 3), by key: the child Episode, when its
        # loop began and when it ended.
        self._flights = {}

    def _call(self, function, *arguments):
        """A function of this Episode, called with this Episode's model as ``episode_model()``."""
        return _within(self._bound.model, function, *arguments)

    def _controller_input(self, view, position, outcome, chosen=None):
        after = view.with_unit(outcome)
        summary = self._binding._summary(after, self._bound)
        context = {'progress_time': self._bound.progress.receipt(position)}
        if isinstance(view.controller_state, ForecastYieldState):
            context['forecast'] = self._forecast_facts(summary, position, chosen, outcome,
                                                       self._flying(after.outcomes))
        member = getattr(type(self._binding), 'items_remaining', None)
        if member is not None:
            remaining = self._call(member, summary)
            if remaining is not None:
                if type(remaining) is not int or remaining < 0:
                    raise TypeError('episode_items_remaining_must_be_none_or_an_integer_at_least_0:'
                                    + self._binding.binding_path + ':' + repr(remaining))
                context['items_remaining'] = remaining
        return JsonRecord({'credit': self._binding._credit_of(summary, self._bound), 'estimation_context': context})

    def _unit_seconds(self):
        """The measured seconds of the unit being completed: from the moment the Episode began choosing it, so the model's
        decision time is in it. Measured in this process, so it needs no progress receipt: the receipts of an Episode
        whose origin was captured on another boot are unavailable."""
        return time.monotonic() - self._began

    def _pending(self, summary, position):
        """Whether unit ``position``'s outcome is pending, from the episode's ``outcome_pending`` (``summary`` after the
        unit). An Episode without children has no unit that can be pending; one with children must answer."""
        path = self._binding.binding_path
        member = getattr(type(self._binding), 'outcome_pending', None)
        if member is None:
            if self._binding.child_slots:
                raise TypeError('forecast_episode_with_children_must_supply_outcome_pending:' + path)
            return False
        pending = self._call(member, summary, self._bound.reader, position)
        if type(pending) is not bool:
            raise TypeError('episode_outcome_pending_must_be_a_boolean:' + path + ':' + repr(pending))
        return pending

    def _flying(self, outcomes):
        """The launches of the children in flight after ``outcomes``, the earliest first (module docstring, step 3).
        Every commission of an in-flight slot is a launch, and the unit that collects a child names its launch by
        its key: the launches no collection names."""
        slots = getattr(type(self._binding), 'in_flight_slots', ())
        collected = {outcome['key'] for outcome in outcomes if outcome['kind'] == 'child' and outcome['slot'] in slots}
        return [outcome for outcome in outcomes if outcome['kind'] == LAUNCHED and outcome['key'] not in collected]

    def _forecast_facts(self, summary, position, chosen, outcome, flying):
        """What a ``ForecastYieldController`` is given with the completion of unit ``position``: the action and its
        max potential, the unit's measured seconds, whether its outcome is pending (a launch is: ``flying``, the
        children in flight after the unit, are owed their collection), and the max potentials the next
        decision offers
        (computed from the summary after the unit, as that decision will compute them). For an Episode that supplies
        ``situations`` also the unit's own situation (asked with its arguments before it ran) and the situations of each
        action the next decision offers."""
        context = self._bound.decision_context(position + 1)
        resume = self._resume(summary, context, forecast=True)
        offered = self._offered_max_potentials(summary, context, resume)
        facts = {'action_type': chosen['action_type'], 'max_potential': _written(chosen['max_potential']),
                 'unit_seconds': self._unit_seconds(), 'decision_seconds': chosen['decision_seconds'],
                 'pending': outcome['kind'] == LAUNCHED or self._pending(summary, position),
                 'refused': _refused(outcome), 'must_continue': resume is not None or bool(flying),
                 'next_offered': {name: _written(max_potential) for name, max_potential in offered.items()}}
        situations = self._situations(summary, {name: None for name in offered}, context, forecast=True)
        if situations is not None:
            facts.update(situation=chosen['situation'], next_situations=situations)
        services = self._services(summary, context, offered)
        if services is not None:
            result = self._call(type(self._binding).service_result, summary, self._bound.reader, position)
            facts['services'] = {**services, 'event': None if result is None else {
                **result, 'at': self._bound.progress.receipt(position)['captured_at']}}
        return facts

    def _services(self, summary, context, offered):
        """What the pricing of a service's unavailability reads (``yield_control.ForecastCost``), from the episode's
        optional ``service_used``: ``None`` when it supplies none, else ``{'uses': {action type: its service or None},
        'now': the decision's recorded clock reading}``."""
        member = getattr(type(self._binding), 'service_used', None)
        if member is None:
            return None
        return {'uses': {name: self._call(member, summary, self._bound.reader, name) for name in offered},
                'now': context.clock.now}

    def _resume(self, summary, context, *, forecast):
        """The resume the Episode owes, from its optional ``resume_action`` (module docstring, step 3): ``None``, or
        ``{'action_type', 'arguments', 'due'}``. ``forecast``: whether the Episode's controller is a forecast controller.
        A forecast Episode with children must supply the member; one with another controller must not."""
        path, binding = self._binding.binding_path, self._binding
        member = getattr(type(binding), 'resume_action', None)
        if member is None:
            if forecast and binding.child_slots:
                raise TypeError('forecast_episode_with_children_must_supply_resume_action:' + path)
            return None
        if not forecast:
            raise TypeError('resume_action_requires_a_forecast_controller:' + path)
        resume = self._call(member, summary, self._bound.reader, context)
        if resume is None:
            return None
        if (not isinstance(resume, Mapping) or set(resume) != {'action_type', 'arguments', 'due'}
                or type(resume['due']) is not bool or not isinstance(resume['arguments'], Mapping)
                or (resume['action_type'] not in binding.tools and resume['action_type'] not in binding.child_slots)):
            raise TypeError('episode_resume_action_must_be_none_or_action_type_arguments_due:' + path + ':'
                            + repr(resume))
        return {'action_type': resume['action_type'], 'arguments': _closed(dict(resume['arguments']), 'resume_arguments'),
                'due': resume['due']}

    def _resume_call(self, resume):
        """The resume as the action it is: a ``ChildCall`` of its slot or a ``ToolCall`` of its tool."""
        if resume['action_type'] in self._binding.child_slots:
            return ChildCall(resume['action_type'], dict(resume['arguments']))
        return ToolCall(resume['action_type'], dict(resume['arguments']))

    def _max_potential_of(self, summary, action_type, arguments, context):
        return _max_potential(self._call(self._binding._member('max_potential'), summary, self._bound.reader,
                                         action_type, arguments, context), self._binding.binding_path, action_type)

    def _offered_max_potentials(self, summary, context, resume):
        """The max potential of every action type a decision offers: the episode's ``offered_actions``; while a resume is
        owed
        (``resume``) its action type must be among them, and when it is due it is the only one."""
        path = self._binding.binding_path
        names = self._call(self._binding._member('offered_actions'), summary, context)
        if (not isinstance(names, (list, tuple)) or len(set(names)) != len(names)
                or any(type(name) is not str or not name for name in names)):
            raise TypeError('episode_offered_actions_must_be_distinct_action_type_names:' + path + ':' + repr(names))
        if resume is not None:
            if resume['action_type'] not in names:
                raise LookupError('episode_resume_not_offered:' + path + ':' + resume['action_type'])
            if resume['due']:
                names = [resume['action_type']]
        return {name: self._max_potential_of(summary, name, None, context) for name in names}

    def _offered(self, summary, position, context, resume):
        """The max potential of every action type this decision offers (journaled for unit ``position``)."""
        offered = self._offered_max_potentials(summary, context, resume)
        self._bound.max_potentials.offered(position, offered)
        return offered

    def _situations(self, summary, arguments_of, context, *, forecast):
        """The situations of the actions of ``arguments_of`` (``{action type: its arguments, or None for every
        arguments it can take now}``), from the episode's optional ``situations`` (module docstring, step 3): ``None``
        when the Episode supplies none (the empty situation everywhere), else ``{action type: [situation, ...]}``, a
        situation a list of names from general to specific; with arguments exactly one. ``forecast``: whether the
        Episode's controller is a forecast controller; one with another controller must not supply the member."""
        path = self._binding.binding_path
        member = getattr(type(self._binding), 'situations', None)
        if member is None:
            return None
        if not forecast:
            raise TypeError('situations_requires_a_forecast_controller:' + path)
        found = {}
        for action_type, arguments in arguments_of.items():
            listed = self._call(member, summary, self._bound.reader, action_type, arguments, context)
            if (not isinstance(listed, (list, tuple)) or (arguments is not None and len(listed) != 1)
                    or any(not isinstance(situation, (list, tuple))
                           or any(type(level) is not str or not level for level in situation) for situation in listed)):
                raise TypeError('episode_situations_must_be_lists_of_names_and_exactly_one_with_arguments:' + path + ':'
                                + str(action_type) + ':' + repr(listed))
            found[action_type] = [list(situation) for situation in listed]
        return found

    def _forecast_rows(self, view, offered, situations, summary, context):
        """The forecast of every offered action, from what the controller has learned (``None`` when the Episode's
        controller is not a ``ForecastYieldController``). ``situations``: what ``_situations`` gave for the same
        actions and arguments the max potentials of ``offered`` were asked with."""
        if not isinstance(view.controller_state, ForecastYieldState):
            return None
        return self._call(view.controller_state.forecast,
                          {name: _written(max_potential) for name, max_potential in offered.items()}, situations,
                          self._services(summary, context, offered))

    def _best(self, summary, action_type, context):
        """The arguments of the commission that reaches the action's max potential asked with ``arguments`` None, from
        the episode's optional ``best_arguments`` (``None`` where the episode has none or no choice of arguments matters)."""
        member = getattr(type(self._binding), 'best_arguments', None)
        if member is None:
            return None
        best = self._call(member, summary, self._bound.reader, action_type, context)
        return None if best is None else _closed(best, 'best_arguments')

    def _shown(self, rows, summary=None, context=None):
        """The forecast rows as the model sees them: facts only, and for an action with a best commission its arguments
        (``best_arguments``: the max potential and forecast of the row are those of exactly that commission). The row
        of an
        Episode that supplies situations also lists the forecast of the action in each situation it can still be taken
        in (``situations``)."""
        shown = []
        for row in rows:
            item = {'action_type': row['action_type'], 'max_potential': row['max_potential'],
                    'forecast_gain': 'unknown' if row['forecast_gain'] is None else row['forecast_gain'],
                    'expected_seconds': 'unknown' if row['expected_seconds'] is None else row['expected_seconds'],
                    'worth': row['worth']}
            if row['seconds_basis'].startswith('service_unavailable_until:'):
                item['seconds_basis'] = row['seconds_basis']
            if 'situations' in row:
                item['situations'] = [
                    {'situation': entry['situation'],
                     'forecast_gain': 'unknown' if entry['forecast_gain'] is None else entry['forecast_gain'],
                     'worth': entry['worth']} for entry in row['situations']]
            best = None if summary is None else self._best(summary, row['action_type'], context)
            if best is not None:
                item['best_arguments'] = best
            shown.append(item)
        return shown

    def _chosen(self, view, position, decision, summary, context, offered, *, collection=False):
        """The action taken: its type, its max potential (asked again with its arguments), the credit before the unit
        and the seconds the decision took. With a ``ForecastYieldController`` its forecast, for that max potential, is
        recorded
        in the estimate ledger before the unit runs. For an Episode that supplies ``situations`` also the one situation
        of its arguments, which its forecast is made in and its ledger row and its facts record. ``collection``: the
        unit collects a child in flight, whose slot need not be among the offered actions."""
        path = self._binding.binding_path
        action_type = decision.name if isinstance(decision, ToolCall) else decision.slot
        if action_type not in offered and not collection:
            raise LookupError('episode_action_not_offered:' + path + ':' + str(action_type))
        arguments = _closed(dict(decision.arguments), 'max_potential_arguments')
        max_potential = self._max_potential_of(summary, action_type, arguments, context)
        self._bound.max_potentials.chosen(position, action_type, max_potential)
        chosen = {'action_type': action_type, 'max_potential': max_potential,
                  'decision_seconds': time.monotonic() - self._began,
                  'before': self._binding._credit_of(summary, self._bound)}
        situations = self._situations(summary, {action_type: arguments}, context,
                                      forecast=isinstance(view.controller_state, ForecastYieldState))
        if situations is not None:
            (chosen['situation'],) = situations[action_type]
        rows = self._forecast_rows(view, {action_type: max_potential}, situations, summary, context)
        if rows is not None:
            self._bound.forecast_ledger.expect(position, action_type, rows[0], context.clock.now)
        elif self._bound.forecast_ledger.in_use:
            # An Episode whose controller is not the forecast one and reads the ledger: its units are one stream.
            self._bound.forecast_ledger.expect(position, LEDGER_STREAM, {
                'forecast_gain': None, 'max_potential': UNBOUNDED_TEXT, 'expected_seconds': None,
                'seconds_basis': 'not_estimated'}, context.clock.now)
        return chosen

    def _unit_input(self, view, position, outcome, chosen):
        """The controller input of a completed unit; the credit's rise is journaled beside the max potential of the
        action."""
        record = self._controller_input(view, position, outcome, chosen)
        rise = record.as_record()['credit'] - chosen['before']
        self._bound.max_potentials.rise(position, rise)
        facts = record.as_record()['estimation_context'].get('forecast')
        if facts is not None:
            self._bound.forecast_ledger.resolve(position, rise, facts['unit_seconds'], facts['decision_seconds'],
                                                facts['pending'], self._bound.progress.receipt(position)['captured_at'])
        elif self._bound.forecast_ledger.in_use:
            self._bound.forecast_ledger.resolve(position, rise, self._unit_seconds(), chosen['decision_seconds'],
                                                False, self._bound.progress.receipt(position)['captured_at'])
        return record

    def _choosing(self, view):
        """The source is choosing the unit after ``view``: that unit's position and the summary it is chosen
        from."""
        position = view.units_consumed
        self._bound.position.begin(position)
        self._began = time.monotonic()
        return position, self._binding._summary(view, self._bound)

    def next_decision(self, view):
        """What the episode's ``decide`` returns for the unit after ``view``: called with the summary
        and the unit's decision context. The model is not asked and no unit is made
        (``EpisodeRun.next_decision``)."""
        position, summary = self._choosing(view)
        return self._call(self._binding._member('decide'), summary, self._bound.decision_context(position))

    def unit_of(self, view, action):
        """The unit after ``view`` of an action the run's caller names in place of the episode's own decision
        (``EpisodeRun.run_unit``)."""
        position, summary = self._choosing(view)
        context = self._bound.decision_context(position)
        resume = self._resume(summary, context, forecast=isinstance(view.controller_state, ForecastYieldState))
        return self._unit(view, position, action, summary, context, self._offered(summary, position, context, resume))

    async def next(self, view):
        position, summary = self._choosing(view)
        context = self._bound.decision_context(position)
        resume = self._resume(summary, context, forecast=isinstance(view.controller_state, ForecastYieldState))
        offered = self._offered(summary, position, context, resume)
        situations = self._situations(summary, {name: None for name in offered}, context,
                                      forecast=isinstance(view.controller_state, ForecastYieldState))
        flying = self._flying(view.outcomes)
        landed = [launched for launched in flying if 'ended' in self._flights.get(launched['key'], ())]
        if landed:
            # The collection of a child whose loop has ended is the unit, at once. The model is not asked.
            return self._collect(view, position, landed[0], summary, context, offered)
        if resume is not None or flying:
            worth = any(row['worth'] for row in self._forecast_rows(view, offered, situations, summary, context))
            if resume is not None and (resume['due'] or not worth):
                # The owed resume is the unit (module docstring, step 3): due, or no offered action is worth its cost
                # and the Episode may not stop. The model is not asked.
                decision = self._resume_call(resume)
                return self._unit(view, position, decision, summary, context, offered)
            if flying and not worth:
                # The owed collection of the earliest child in flight is the unit. The model is not asked.
                return self._collect(view, position, flying[0], summary, context, offered)
        decide, act = self._binding._member('decide'), self._binding._member('action')
        decision = self._call(decide, summary, context)
        if isinstance(decision, ModelRequest):
            rows = self._forecast_rows(view, offered, situations, summary, context)
            if rows is not None:
                decision = replace(decision, context={**decision.context, FORECASTS_KEY: self._shown(rows, summary, context)})
            response = await self._bound.model.complete(decision.role, decision.instructions, decision.context,
                                                        decision.output_schema)
            # The task turns the model's answer into the step and the step runs: nothing judges the answer afterwards.
            decision = self._call(act, response, summary, self._bound.reader, context)
        return self._unit(view, position, decision, summary, context, offered)

    def _unit(self, view, position, decision, summary, context, offered):
        """The unit of an action. An action is a ``ToolCall`` or a ``ChildCall``: the task cannot end its
        Episode, so anything else is an error of the episode's ``decide`` or ``action``. Of a child the message is made
        first (``msg_to_child``, given what the task's action carries): the commission is what the task's arguments and
        the message's own fields say together, and that is what is priced, recorded and journaled."""
        if isinstance(decision, ToolCall):
            return self._tool(view, position, decision, self._chosen(view, position, decision, summary, context, offered))
        if isinstance(decision, ChildCall):
            binding = self._binding
            if decision.slot not in self._builders:
                raise LookupError('task_child_slot_not_declared:' + binding.binding_path + ':' + str(decision.slot))
            message = self._call(binding._member('msg_to_child'), decision.slot,
                                 _closed(dict(decision.arguments), 'child_arguments'), summary)
            if not isinstance(message, ChildMessage):
                raise TypeError('msg_to_child_must_return_a_ChildMessage:' + binding.binding_path)
            decision = ChildCall(decision.slot, {**decision.arguments, **message.message})
            chosen = self._chosen(view, position, decision, summary, context, offered)
            if decision.slot in getattr(type(binding), 'in_flight_slots', ()):
                return self._launch(view, position, decision, message, chosen)
            return self._child(view, position, decision, summary, message, chosen)
        raise TypeError('task_action_must_be_a_ToolCall_or_a_ChildCall:' + self._binding.binding_path + ':'
                        + repr(decision))

    def _tool(self, view, position, call, chosen):
        tools, bound = self._binding.tools, self._bound
        if call.name not in tools:
            raise LookupError('task_tool_not_declared:' + self._binding.binding_path + ':' + str(call.name))
        arguments = _closed(dict(call.arguments), 'tool_arguments')
        label = 'tool:' + call.name + ':' + str(position)

        async def extract(_call):
            attempt = bound.attempts.begin(position, label, arguments)
            token = _EPISODE_MODEL.set(bound.model)
            try:
                value = tools[call.name](arguments, bound.context(attempt))
                if inspect.isawaitable(value):
                    value = await value
            finally:
                _EPISODE_MODEL.reset(token)
            bound.attempts.end()
            outcome = _closed({'kind': 'tool', 'tool': call.name, 'arguments': arguments, 'outcome': value,
                               'produced': bound.custody.attempt_produced()}, 'tool_outcome')
            bound.custody.tool_returned(outcome['outcome'])
            return outcome
        return Leaf(call, extract, lambda _call, outcome: self._unit_input(view, position, outcome, chosen), label)

    def _child(self, view, position, call, summary, message, chosen):
        binding, bound = self._binding, self._bound
        builder = self._builders[call.slot]
        arguments = _closed(dict(call.arguments), 'child_arguments')
        asked = _closed({'slot': call.slot, 'arguments': arguments,
                         'message': {'objective': message.objective, 'message': dict(message.message),
                                     'assignment': dict(message.assignment), 'selection': list(message.selection)}},
                        'child_commission')
        key = call.slot + '_' + str(position)
        bound.attempts.begin(position, key, asked)
        contract = _report_contract(message.objective)
        goal = EpisodeGoal.child(bound.request.goal, objective=message.objective,
                                 result_contract=contract.as_record())
        child = builder(key, Commission(EpisodeRequest(goal, JsonRecord(message.message), contract),
                                        message.assignment, tuple(message.selection)))
        read = binding._member('read_from_child')

        def project(result, completion, request):
            admitted = builder.admit(result, message.selection)
            report = _closed(self._call(read, call.slot, admitted, summary, bound.reader), 'child_report')
            outcome = {**asked, 'kind': 'child', 'completion': completion.as_record(), 'result': admitted,
                       'report': report}
            return ChildProjection({REPORT_FIELD: report}, outcome, self._unit_input(view, position, outcome, chosen))
        return ChildEpisodeUnit(child, project)

    def _flight(self, key, asked):
        """The child Episode of the commission ``asked`` (``{'slot', 'arguments', 'message'}``), built under ``key``
        to be put in flight, with what this process keeps of its flight: when its loop began and when it ended."""
        message = asked['message']
        contract = _report_contract(message['objective'])
        goal = EpisodeGoal.child(self._bound.request.goal, objective=message['objective'],
                                 result_contract=contract.as_record())
        child = self._builders[asked['slot']](key, Commission(
            EpisodeRequest(goal, JsonRecord(message['message']), contract), message['assignment'],
            tuple(message['selection'])))
        flight, closing = {'began': time.monotonic()}, child.on_close

        async def on_close(record):
            flight['ended'] = time.monotonic()
            if closing is not None:
                value = closing(record)
                if inspect.isawaitable(value):
                    await value
        flight['child'] = replace(child, on_close=on_close)
        self._flights[key] = flight
        return flight

    def _launch(self, view, position, call, message, chosen):
        """The unit that puts the child of a commission of an in-flight slot in flight (module docstring, step 3)."""
        if not isinstance(view.controller_state, ForecastYieldState):
            raise TypeError('in_flight_slots_require_a_forecast_controller:' + self._binding.binding_path)
        asked = _closed({'slot': call.slot, 'arguments': _closed(dict(call.arguments), 'child_arguments'),
                         'message': {'objective': message.objective, 'message': dict(message.message),
                                     'assignment': dict(message.assignment), 'selection': list(message.selection)}},
                        'child_commission')
        key = call.slot + '_' + str(position)
        label = 'launch:' + key
        self._bound.attempts.begin(position, label, asked)
        child = self._flight(key, asked)['child']
        outcome = _closed({**asked, 'kind': LAUNCHED, 'key': key}, 'launch_outcome')
        return ChildLaunchUnit(child, lambda: (outcome, self._unit_input(view, position, outcome, chosen)), label)

    def _collect(self, view, position, launched, summary, context, offered):
        """The unit that collects the child in flight of the launch outcome ``launched``: it waits for the child's
        loop and is the unit of the launch's commission (module docstring, step 3). A child this process did not put
        in flight (a resumed run) is built here and run by the unit."""
        binding, bound = self._binding, self._bound
        key = launched['key']
        asked = _closed({name: launched[name] for name in ('slot', 'arguments', 'message')}, 'child_commission')
        call = ChildCall(asked['slot'], dict(asked['arguments']))
        chosen = self._chosen(view, position, call, summary, context, offered, collection=True)
        bound.attempts.begin(position, key, asked)
        flight = self._flights[key] if key in self._flights else self._flight(key, asked)
        builder, read = self._builders[call.slot], binding._member('read_from_child')

        def project(result, completion, request):
            admitted = builder.admit(result, tuple(asked['message']['selection']))
            report = _closed(self._call(read, call.slot, admitted, summary, bound.reader), 'child_report')
            outcome = {**asked, 'kind': 'child', 'key': key, 'completion': completion.as_record(), 'result': admitted,
                       'report': report}
            # The unit's seconds are those the child was in flight.
            self._began = time.monotonic() - (flight['ended'] - flight['began'])
            return ChildProjection({REPORT_FIELD: report}, outcome, self._unit_input(view, position, outcome, chosen))
        return ChildEpisodeUnit(flight['child'], project)

    def build_result(self, record):
        completion = {'ended_by': record.ended_by, 'units_consumed': record.units_consumed,
                      'credit': closing_credit(record, self._binding.binding_path)}
        return JsonRecord(self._call(self._binding._member('final_to_parent'),
                                     self._binding._summary(self.episode.view_of(record), self._bound), completion,
                                     self._bound.selection))


__all__ = ['ALWAYS_RETURNED', 'UNBOUNDED', 'ChildCall', 'ChildMessage', 'EpisodeBinding', 'ModelRequest',
           'SUPPLIED_BY_FILE', 'SIGNATURES', 'ToolCall', 'YIELD_CONTROLLERS', 'closing_credit',
           'controller_input_schema', 'episode_model']
