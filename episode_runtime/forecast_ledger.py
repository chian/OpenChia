"""The runner's access to the estimate ledger for an Episode whose yield controller is a ``ForecastYieldController``.

Only the runner builds a ``ForecastLedger`` (``BoundEpisode.forecast_ledger``). It is given to the forecast controller
(read access: ``history``) and used by the Episode's source to record, in the ledger (``EstimateTable``,
``estimate_table.py``), what was expected of every unit before it ran (``expect``) and what happened (``resolve``).
No episode function, tool or model is handed it, so nothing a model does writes the ledger.

A unit's action kind is ``<binding path>:<action type>`` (for example ``a101/sequence_homology_evidence:bvbrc_msa``),
so the history of a kind carries over to every later run of the same episode. The ledger key of a unit is
``forecast:<episode id>:<position>``.

``history`` is the earlier runs' record of one action kind, in the form the forecast controller reads (``yield_control.ForecastYieldController``). It is
recorded in the run journal the first time it is asked for in an Episode (like a clock point), so a resumed run, and
every replay of a decision, sees the history it first saw, whatever the ledger holds by then. The rows of this
Episode's own units are left out of it (they enter the controller as its own observations).

The definition: the forecast controller hands the ledger, once (``define``), the function that names, per action type,
the definition of credit and max potential that action's shares are on (``ForecastParameters.definition_of``: the
credit's definition and the action's own max potential version, so changing one action's max potential leaves every
other action's history whole). Every forecast row ``expect`` writes records its action's definition, and the shares of
``history`` (``rows``) are only the resolved rows of the action kind whose recorded definition is the action's; a row
that records none (written before definitions were recorded) or another one gives no share, since a share learned under
another credit or max potential is on another scale. Seconds are not credit: the measured seconds of ``history`` (``seconds``: unit and
decision seconds) are every resolved row of the kind whatever its definition, and the measured jobs (``jobs``, the service
jobs' own rows: each job's duration, the size its row recorded and its weight) likewise. Writing or reading without a definition raises.

A pending unit (``pending`` of the unit's forecast facts: its action started work, such as a job a child launched and
returned parked, that a later unit of the same action finishes) is resolved with the outcome ``pending``: its rise and
seconds are written as the facts they are, and ``history`` skips the row for both the shares and the seconds, since its
rise measures nothing of its action yet and its seconds cover only the start. The later unit that continues the work is
resolved ``finished`` and is the observation. A forecast row resolved with any other outcome raises.

The situation (the owner, 2026-11-25: "Yes, that is much better if you can cluster by situation"): an Episode whose
binding supplies ``situations`` (``method_loop.episode_type``) has every unit's forecast row carry the one situation of
its action (``situations`` of the controller's forecast row), and ``expect`` writes it as ``situation`` of the
expectation (a list of names, general to specific). ``history`` gives each share its ``situation`` when its row
recorded one; a row that recorded none (every row of an Episode that supplies no situations, and every row written
before situations existed) is given without the key, and the controller reads it as the empty situation. Nothing else
about a row or a history changes, so those of an Episode that supplies no situations are what they were.
"""
from __future__ import annotations

from datetime import datetime, timezone

from yield_control import UNBOUNDED_TEXT

KEY_PREFIX = 'forecast:'
OUTCOME = 'finished'
PENDING = 'pending'
ROWS_LIMIT = 1_000_000


def _seconds(value):
    return datetime.fromisoformat(value).timestamp()


class ForecastLedger:
    def __init__(self, run_services, user, recorder, *, episode_id, binding_path):
        self._services, self._user, self._recorder = run_services, user, recorder
        self._episode_id, self._binding_path = episode_id, binding_path
        self._definition_of = None

    def define(self, definition_of):
        """The function naming, per action type, the definition of credit and max potential its forecasts are on; given
        once, by the controller."""
        if not callable(definition_of):
            raise ValueError('forecast_ledger_definition_required')
        if self._definition_of is not None:
            raise RuntimeError('forecast_ledger_already_has_a_definition')
        self._definition_of = definition_of

    def _defined(self, action_type):
        if self._definition_of is None:
            raise RuntimeError('forecast_ledger_has_no_definition')
        definition = self._definition_of(action_type)
        if type(definition) is not str or not definition:
            raise ValueError('forecast_ledger_definition_required:' + action_type)
        return definition

    @property
    def in_use(self):
        """Whether the Episode's yield controller took this ledger: the yield controller gave the ledger a definition."""
        return self._definition_of is not None

    def _table(self):
        return self._services.service('estimate_table', self._user)

    def kind(self, action_type):
        return self._binding_path + ':' + action_type

    def key(self, position):
        return KEY_PREFIX + self._episode_id + ':' + str(position)

    # -- history: read -----------------------------------------------------------------------------------------
    def history(self, action_type, job_prefix, forget):
        """The recorded history of ``action_type`` for the controller: ``{'rows': [{'max_potential', 'gain', 'weight'}],
        'seconds': [{'seconds', 'decision_seconds'}], 'jobs': [{'seconds', 'size', 'weight'}]}``: ``rows`` (the shares) only those
        recorded under the action's definition, each with its ``'situation'`` when its row recorded one,
        ``seconds`` every resolved row of the kind whatever its definition;
        a row resolved ``pending`` is in neither;
        ``job_prefix`` (or ``None``) names the ledger kinds of the jobs the action launches and ``forget`` weights the
        rows by the table's forgetting policy (and drops those past it); each job is given with the size its row
        recorded (the numbers of its expectation's ``job``; none: empty) and that weight. A history journaled before
        the seconds were kept apart (no ``seconds``) or with bare job durations (no ``jobs``) raises: it cannot be read
        under this rule."""
        name = 'forecast_history.' + action_type
        definition = self._defined(action_type)
        history = self._recorder.recorded(name, lambda: self._read(action_type, job_prefix, forget, definition))
        if set(history) != {'rows', 'seconds', 'jobs'}:
            raise RuntimeError('forecast_history_journaled_before_per_action_definitions:' + action_type)
        return history

    def _read(self, action_type, job_prefix, forget, definition):
        table = self._table()
        now = datetime.now(timezone.utc).timestamp()
        policy = table.policy()

        def weight(row):
            if not forget:
                return 1.0
            age = now - _seconds(row['expected_at'])
            if age > policy['history_seconds']:
                return None
            return 2 ** (-max(age, 0.0) / policy['history_half_life_seconds'])
        own = KEY_PREFIX + self._episode_id + ':'
        rows, seconds = [], []
        for row in table.rows(self.kind(action_type), ROWS_LIMIT):
            if row['actual'] is None or row['key'].startswith(own) or weight(row) is None:
                continue
            actual, expected = row['actual'], row['expected']
            if actual['outcome'] == PENDING:
                continue
            if actual['outcome'] != OUTCOME:
                raise RuntimeError('forecast_row_outcome_unknown:' + row['key'] + ':' + str(actual['outcome']))
            seconds.append({'seconds': actual['duration_seconds'], 'decision_seconds': actual['decision_seconds']})
            if expected.get('definition') == definition:
                share = {'max_potential': expected['max_potential'], 'gain': actual['gain'], 'weight': weight(row)}
                if 'situation' in expected:
                    share['situation'] = expected['situation']
                rows.append(share)
        jobs = []
        if job_prefix is not None:
            for kind in table.kinds():
                if kind.startswith(job_prefix):
                    jobs += [{'seconds': row['actual']['duration_seconds'],
                              'size': {key: value for key, value in row['expected'].get('job', {}).items()
                                       if type(value) in (int, float)},
                              'weight': weight(row)} for row in table.rows(kind, ROWS_LIMIT)
                             if row['actual'] is not None and row['actual']['outcome'] == OUTCOME
                             and 'duration_seconds' in row['actual'] and weight(row) is not None]
        return {'rows': rows, 'seconds': seconds, 'jobs': jobs}

    # -- the unit's expectation and resolution: written by the runner only ------------------------------------
    def expect(self, position, action_type, row, at):
        """Record, before unit ``position`` runs, what the controller forecast for its action (``row``: one row of
        its forecast), with the definition of its action it was made under. A forecast that is unknown is written as a gain
        of 0 with ``forecast`` null. The row of an Episode that supplies situations carries ``situations``: for a unit
        that is exactly the one situation of its action, written as ``situation`` (any other number raises)."""
        forecast, max_potential = row['forecast_gain'], row['max_potential']
        value = 0.0 if forecast is None else forecast
        upper = value if max_potential == UNBOUNDED_TEXT else max_potential
        expectation = {
            'gain': {'value': value, 'lower': 0.0, 'upper': upper},
            'cost': 0.0 if row['expected_seconds'] in (None, UNBOUNDED_TEXT) else row['expected_seconds'],
            'max_potential': max_potential, 'forecast': forecast, 'expected_seconds': row['expected_seconds'],
            'seconds_basis': row['seconds_basis'], 'definition': self._defined(action_type)}
        if 'situations' in row:
            if len(row['situations']) != 1:
                raise ValueError('forecast_ledger_unit_has_exactly_one_situation:' + action_type)
            expectation['situation'] = list(row['situations'][0]['situation'])
        self._table().expect(self.kind(action_type), expectation, key=self.key(position), at=at)

    def resolve(self, position, rise, unit_seconds, decision_seconds, pending, at):
        """Record what unit ``position`` obtained: the rise of the credit and its measured seconds, with the outcome
        ``finished``, or ``pending`` when the unit's outcome is pending (``history`` then skips the row)."""
        if type(pending) is not bool:
            raise ValueError('forecast_ledger_pending_must_be_a_boolean')
        self._table().resolve(self.key(position), {
            'gain': rise, 'cost': unit_seconds, 'outcome': PENDING if pending else OUTCOME,
            'duration_seconds': unit_seconds, 'decision_seconds': decision_seconds}, at=at)
