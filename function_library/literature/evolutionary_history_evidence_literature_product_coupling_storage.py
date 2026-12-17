"""Selected A105 product/cofactor views with authenticated, scoped custody.

Fresh population alone reads scientific source bytes and runs the frozen pure
reader/calculator. Saved reads check original records and structural bindings;
they do not parse source statistics or recalculate scientific components.
"""
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import re

from function_library.forms.evolutionary_history_evidence_communication import plain
from function_library.records.evolutionary_history_evidence_domain import (
    ContractError,
    canonical,
    identity,
    obj,
    validate_schema,
)
from function_library.literature.evolutionary_history_evidence_literature_rate_storage import LiteratureRateRepository
from function_library.literature.evolutionary_history_evidence_literature_product_coupling_inputs import (
    CONTEXT_FIELDS,
    QUANTITY_MEANINGS,
    RELATIONSHIPS,
    NU_STATUSES,
    ORIGINS,
    product_coupling_population_schema,
    product_coupling_extraction_schema,
    read_product_coupling_inputs,
)
from function_library.literature.evolutionary_history_evidence_literature_product_coupling_calculations import (
    COMPONENTS,
    FORMULAS,
    QUALIFICATIONS,
    product_coupling_cell_schema,
    product_coupling_sheet_schema,
    populate_product_coupling,
)

PROVIDER = 'literature.a105.product_coupling'
VERSION = 'literature_product_coupling_record'
NAMESPACE = 'literature_product_coupling_cells'
REQUESTED = 'requested_product_coupling_components'
VIEW = 'product_coupling_components'
SCOPE = 'source_product_coupling'
PROJECTION_VERSION = 'product_coupling_projection'
MODEL_COMPONENTS = frozenset(('productive_fraction', 'calculated_coupling_percent',
    'displayed_coupling_difference_pp', 'productive_fraction_variance',
    'productive_fraction_standard_uncertainty'))
UNCERTAINTY_COMPONENTS = frozenset(('product_per_cofactor_variance',
    'productive_fraction_variance', 'productive_fraction_standard_uncertainty'))


def _array(schema):
    return {'type': 'array', 'items': deepcopy(schema)}


def _ref(nullable=False, namespace='source'):
    return {'type': ['string', 'null'] if nullable else 'string', 'format': 'reference',
        'x-reference-namespace': namespace}


def _nullable(schema):
    return {'anyOf': [schema, {'type': 'null'}]}


def _exact_schema():
    return obj({'numerator': {'type': 'string', 'pattern': r'^-?[0-9]+$'},
        'denominator': {'type': 'string', 'pattern': r'^[1-9][0-9]*$'}})


def _location_schema():
    return obj({'source_ref': _ref(), 'artifact_ref': _ref(namespace='artifact'),
        'representation': {'enum': ['original', 'text']},
        'start': {'type': 'integer', 'minimum': 0}, 'end': {'type': 'integer', 'minimum': 1}})


def _meaning_schema():
    return _nullable(obj({**_location_schema()['properties'],
        'display_text': {'type': 'string', 'minLength': 1},
        'status': {'enum': ['selected', 'unrequested_numbers_withheld', 'numerical_scope_unresolved']},
        'unavailable_reason': {'enum': ['unrequested_numerical_scope_unresolved', None]}}))


def product_coupling_cells_schema():
    interpreted = lambda values: obj({'value': {'enum': list(values)}, 'support': _array(_meaning_schema())})
    quantity = _nullable(obj({'label': _meaning_schema(), 'unit': _meaning_schema(),
        **{name: interpreted(values) for name, values in QUANTITY_MEANINGS.items()},
        'measurement_key': {'type': ['string', 'null']},
        'physical_identity_key': {'type': ['string', 'null']},
        'physical_identity': _meaning_schema(), 'dependency_support': _array(_meaning_schema())}))
    model = _nullable(obj({'kind': {'const': 'interpreted_reaction_account'},
        'direction': {'const': 'cofactor_per_product'}, 'status': {'enum': list(NU_STATUSES)},
        'exact_value': _nullable(_exact_schema()), 'model_key': {'type': ['string', 'null']},
        'support': _array(_meaning_schema())}))
    covariance_fields = product_coupling_extraction_schema()['properties']['covariance']['properties']
    covariance = _nullable(obj({name: deepcopy(value) for name, value in covariance_fields.items()
        if name != 'matrix_exact'}))
    row = obj({**product_coupling_cell_schema()['properties'],
        'sheet_ref': _ref(), 'evidence_source_ref': _ref(), 'evaluation_scope': {'const': SCOPE},
        'component': {'enum': list(COMPONENTS)}, 'source_kind': {'enum': list(ORIGINS)},
        'source_meanings': obj({name: _meaning_schema() for name in CONTEXT_FIELDS}),
        'quantity_meanings': obj({role: quantity for role in ('product', 'cofactor', 'reported_coupling')}),
        'relationships': obj({name: interpreted(values) for name, values in RELATIONSHIPS.items()}),
        'reaction_account': model, 'covariance': covariance,
        'source_scope': _array(_ref()), 'withheld_locations': _array(_location_schema()),
        'model_support_locations': _array(_location_schema()),
        'qualifications': {'const': list(QUALIFICATIONS)}})
    return {'type': 'array', 'items': row, 'x-source': NAMESPACE}


def _locations(extraction):
    return [{**{name: item['number']['selector']['witness'][name]
                for name in ('source_ref', 'artifact_ref', 'representation')},
             'start': item['number']['number_start_bytes'], 'end': item['number']['number_end_bytes']}
        for role in ('product', 'cofactor', 'reported_coupling')
        if (item := extraction['quantities'][role]) is not None and item['number'] is not None]


_VISIBLE_NUMBER = re.compile(r'(?<![A-Za-z0-9_.])[+−-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)'
    r'(?:[eE][+−-]?[0-9]+)?(?![A-Za-z0-9_.])')
# A narrow literal condition can keep its actual numeric setting. This is a
# presentation grammar, not a claim to identify arbitrary numbers in prose.
_SETTING_NUMBER = r'[0-9]+(?:\.[0-9]+)?'
_SETTING = (r'(?:pH\s*'+_SETTING_NUMBER+r'|(?:at\s*|temperature\s*)?'+_SETTING_NUMBER
    +r'\s*(?:°?C|K)|(?:in\s*)?(?:buffer\s*)?'+_SETTING_NUMBER
    +r'\s*(?:mM|µM|μM|uM|nM|M)(?:\s+[A-Za-z][A-Za-z0-9()-]*)?)')
_CONDITION = re.compile(r'\s*'+_SETTING+r'(?:\s*(?:at|and|,|;)\s*'+_SETTING+r')*\s*[.]?\s*', re.I)
_STATISTICAL_PREFIX = re.compile(r'\b(?:SD|SEM|SE|mean|CV|variance|uncertainty|CI|activity|rate|turnover|coupling)\b', re.I)


def _meaning(witness, locations, *, unit=False, condition=False):
    """Exact markerless saved-display policy from the immutable218pin001."""
    if witness is None:
        return None
    raw = witness['quote'].encode(); flags = [False] * len(raw)
    for location in locations:
        if (location['artifact_ref'] == witness['artifact_ref']
                and witness['start'] < location['end'] and location['start'] < witness['end']):
            a = max(witness['start'], location['start']) - witness['start']
            b = min(witness['end'], location['end']) - witness['start']
            flags[a:b] = [True] * (b-a)
    chunks, start = [], 0
    while start < len(raw):
        end = start+1
        while end < len(raw) and flags[end] == flags[start]:
            end += 1
        chunks.append('[unrequested numerical operand]' if flags[start] else raw[start:end].decode())
        start = end
    shown = ''.join(chunks)
    visible = re.sub(r'<[^>]+>', ' ', shown)
    numeric = bool(_VISIBLE_NUMBER.search(visible))
    # Known operand coordinates are masked even inside same-artifact aliases.
    # Unknown table/prose statistics are withheld as a partial projection. Only
    # separately selected bounded literal conditions and units bypass this.
    safe_literal = unit or bool(condition and not _STATISTICAL_PREFIX.search(visible)
        and _CONDITION.fullmatch(visible))
    unresolved = numeric and not safe_literal
    if re.search(r'<(?:table|tr|td|th)\b', witness['quote'], re.I) and numeric:
        unresolved = True
    # Preserve molecule/product definitions and nonnumeric qualifications even
    # when the broad witness cannot classify its remaining numbers. This is a
    # redacted display, not invented source positions or a reconstructed quote.
    partial = ('[Mixed numerical source context retained; requested operand scope unresolved.] '
        + _VISIBLE_NUMBER.sub('[unclassified numerical context withheld]', visible))
    return {**{name: witness[name] for name in ('source_ref', 'artifact_ref', 'representation', 'start', 'end')},
        'display_text': partial if unresolved else shown,
        'status': 'numerical_scope_unresolved' if unresolved else 'unrequested_numbers_withheld' if any(flags) else 'selected',
        'unavailable_reason': 'unrequested_numerical_scope_unresolved' if unresolved else None}


# A bounded chemical identifier is not an assay value. This increment supports
# the position/stereochemical camphor-product names in the retained207case;
# neither arbitrary digit-prefixed prose nor numerical ranges qualify.
_CHEMICAL_NAME = re.compile(r'(?<![A-Za-z0-9_])[0-9]+(?:,[0-9]+)*-'
    r'(?:(?:exo|endo|cis|trans|R|S)-)?(?:hydroxy|oxo|amino|deoxy)camphor(?![A-Za-z0-9_])', re.I)
_STATISTIC_NUMBER = re.compile(r'(\b(?:SD|SEM|SE|mean|CV|variance|uncertainty|CI|activity|rate|turnover|coupling)'
    r'\s*[:=]?\s*)([+−-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+−-]?[0-9]+)?)', re.I)
_UNIT_ADJACENT_NUMBER = re.compile(r'(?<![A-Za-z0-9_.])[+−-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)'
    r'(?:[eE][+−-]?[0-9]+)?(?=(?:mM|µM|μM|uM|nM|M|percent|%)(?![A-Za-z0-9_]))', re.I)


def _meaning(witness, locations, *, unit=False, condition=False):
    """New projection policy; preserve bounded chemical names, redact statistics."""
    if witness is None:
        return None
    # Coordinate masking follows the original artifact/span policy. Classify
    # that display afresh; the helper's already redacted display cannot be
    # used here because chemical locants must still be available.
    raw = witness['quote'].encode(); flags = [False] * len(raw)
    for location in locations:
        if (location['artifact_ref'] == witness['artifact_ref']
                and witness['start'] < location['end'] and location['start'] < witness['end']):
            a = max(witness['start'], location['start']) - witness['start']
            b = min(witness['end'], location['end']) - witness['start']
            flags[a:b] = [True] * (b-a)
    chunks, start = [], 0
    while start < len(raw):
        end = start+1
        while end < len(raw) and flags[end] == flags[start]:
            end += 1
        chunks.append('[unrequested numerical operand]' if flags[start] else raw[start:end].decode())
        start = end
    shown = ''.join(chunks); visible = re.sub(r'<[^>]+>', ' ', shown)
    chemical = []
    def protect(match):
        # Alphabet-only placeholder cannot masquerade as a statistic or model
        # value. It is restored solely to this exact matched source substring.
        token = 'CHEMICALLOCANT' + chr(0xE000+len(chemical))
        chemical.append((token, match.group()))
        return token
    protected = _CHEMICAL_NAME.sub(protect, visible)
    numeric = bool(_VISIBLE_NUMBER.search(protected) or _STATISTIC_NUMBER.search(protected)
        or _UNIT_ADJACENT_NUMBER.search(protected))
    safe_literal = unit or bool(condition and not _STATISTICAL_PREFIX.search(visible)
        and _CONDITION.fullmatch(visible))
    unresolved = numeric and not safe_literal
    if re.search(r'<(?:table|tr|td|th)\b', witness['quote'], re.I) and numeric:
        unresolved = True
    display = shown
    if unresolved:
        redacted = _STATISTIC_NUMBER.sub(lambda match: match.group(1)+'[unclassified numerical context withheld]', protected)
        redacted = _UNIT_ADJACENT_NUMBER.sub('[unclassified numerical context withheld]', redacted)
        redacted = _VISIBLE_NUMBER.sub('[unclassified numerical context withheld]', redacted)
        for token, original in chemical:
            redacted = redacted.replace(token, original)
        display = '[Mixed numerical source context retained; requested operand scope unresolved.] ' + redacted
    return {**{name: witness[name] for name in ('source_ref', 'artifact_ref', 'representation', 'start', 'end')},
        'display_text': display, 'status': 'numerical_scope_unresolved' if unresolved else
            'unrequested_numbers_withheld' if any(flags) else 'selected',
        'unavailable_reason': 'unrequested_numerical_scope_unresolved' if unresolved else None}


def _projection_policy(saved):
    if 'projection_version' not in saved:
        return _meaning
    if saved['projection_version'] != PROJECTION_VERSION:
        raise ContractError('product_coupling_saved_projection_version_unsupported')
    return _meaning


def _project_saved(saved, reference, components):
    data = saved['extraction']; locations = saved['numerical_scope_locations']
    policy = _projection_policy(saved)
    meaning = lambda w: policy(w, locations)
    interpreted = lambda v: {'value': v['value'], 'support': [meaning(w) for w in v['witnesses']]}
    quantities = {}
    for role, item in data['quantities'].items():
        quantities[role] = None if item is None else {
            'label': meaning(item['quantity_label']),
            'unit': None if item['unit'] is None else policy(item['unit']['witness'], locations,
                unit=item['unit']['canonical_unit'] is not None),
            **{name: interpreted(item[name]) for name in QUANTITY_MEANINGS},
            'measurement_key': None if item['number'] is None else item['number']['measurement_key'],
            'physical_identity_key': item['physical_identity_key'],
            'physical_identity': meaning(item['physical_identity']),
            'dependency_support': [meaning(w) for w in item['dependency_witnesses']]}
    metadata = {'sheet_ref': reference, 'evidence_source_ref': saved['input_source_ref'],
        'evaluation_scope': SCOPE, 'source_kind': data['source_kind'],
        'source_meanings': {name: None if value is None else policy(value['witness'], locations,
            condition=name in ('product_conditions', 'cofactor_conditions'))
            for name, value in data['context'].items()},
        'quantity_meanings': quantities,
        'relationships': {name: interpreted(value) for name, value in data['relationships'].items()},
        'source_scope': deepcopy(saved['input_source_refs']), 'withheld_locations': deepcopy(locations),
        'model_support_locations': [{name: w[name] for name in
            ('source_ref', 'artifact_ref', 'representation', 'start', 'end')}
            for w in data['nu_cofactor_per_product']['witnesses']],
        'qualifications': list(QUALIFICATIONS)}
    rows = []
    for name in components:
        nu = data['nu_cofactor_per_product']
        model = None if name not in MODEL_COMPONENTS else {
            **{key: deepcopy(nu[key]) for key in ('kind', 'direction', 'status', 'exact_value', 'model_key')},
            'support': [meaning(w) for w in nu['witnesses']]}
        covariance = None if name not in UNCERTAINTY_COMPONENTS else {
            key: deepcopy(value) for key, value in data['covariance'].items() if key != 'matrix_exact'}
        rows.append({**deepcopy(metadata), 'component': name, **deepcopy(saved['sheet']['cells'][name]),
            'reaction_account': model, 'covariance': covariance})
    return rows


class LiteratureProductCouplingRepository(LiteratureRateRepository):
    provider, record_version, components = PROVIDER, VERSION, COMPONENTS
    binding_fields = ()


    @staticmethod
    def _components(values):
        if (not isinstance(values, (list, tuple)) or any(type(v) is not str or v not in COMPONENTS for v in values)
                or len(set(values)) != len(values)):
            raise ContractError('product_coupling_component_selection_invalid')
        return list(values)

    def _ancestors(self, scope, references):
        result = list(dict.fromkeys(references))
        for ref in result:
            for parent in self._native_provenance(scope, ref).get('parent_source_refs', ()):
                if parent not in result:
                    result.append(parent)
        return result

    def populate(self, context, arguments, operation_key):
        args = plain(arguments); validate_schema(args, product_coupling_population_schema())
        requested = self._components(plain(context.assignment.get(REQUESTED, [])))
        request = {'operation_key': operation_key,
            'scope': plain(context.scope), 'arguments': args, 'components': requested, 'role': context.role,
            'assignment': plain(context.assignment)}
        source = self._native_source(context, args['source_ref'])
        read_sizes = {}
        def read_source(ref, representation):
            row = self._native_source(context, ref)
            artifact = row['artifact_ref'] if representation == 'original' else row.get('text_ref')
            if artifact is None:
                raise ContractError('literature_source_representation_unavailable')
            raw = self.store.get_artifact(artifact)
            if artifact != 'artifact_' + hashlib.sha256(raw).hexdigest():
                raise ContractError('product_coupling_source_artifact_hash_mismatch')
            read_sizes[(ref, representation)] = len(raw)
            return {'artifact_ref': artifact, 'content': raw}
        extraction = read_product_coupling_inputs(args, read_source=read_source)
        sheet = populate_product_coupling(extraction)
        direct = extraction['source_refs']; parents = self._ancestors(context.scope, direct)
        locations = _locations(extraction)
        cov = extraction['covariance']
        if cov['source_ref'] is not None and read_sizes[(cov['source_ref'], 'original')] > 0:
            locations.append({'source_ref': cov['source_ref'], 'artifact_ref': cov['artifact_ref'],
                'representation': 'original', 'start': 0, 'end': read_sizes[(cov['source_ref'], 'original')]})
        payload = {'version': VERSION, 'projection_version': PROJECTION_VERSION,
            'input_source_ref': args['source_ref'], 'input_artifact_ref': source['artifact_ref'],
            'selection': args, 'direct_input_source_refs': direct, 'input_source_refs': parents,
            'source_metadata': {ref: self.store.get(ref) for ref in parents}, 'numerical_scope_locations': locations,
            'extraction': extraction, 'sheet': sheet}
        with self.store.transaction():
            artifact = self.store.artifact(canonical(payload), 'application/json')
            req_ref = self.store.artifact(canonical(request), 'application/json')
            value = {'provider': PROVIDER, 'accession': None, 'uri': None, 'artifact_ref': artifact,
                'text_ref': artifact, 'request_ref': req_ref, 'version': VERSION, 'retrieved_at': None, 'parent_source_refs': parents}
            reference = identity('source', {'origin': 'tool', 'record': value})
            exists = self.store.holds(reference)
            self.store.put('source', value, origin='tool', scope=plain(context.scope))
            rows = _project_saved(payload, reference, requested); validate_schema(rows, product_coupling_cells_schema())
            outcome = {'status': 'completed', 'operation_ref': identity('operation', {'key': operation_key}), 'record_refs': [reference],
                'changed_record_refs': [] if exists else [reference],
                'result': {'sheet_ref': reference, 'view': VIEW, 'cells': rows}, 'feedback': None}

        return outcome

    def _json(self, reference):
        raw = self.store.get_artifact(reference)
        if 'artifact_' + hashlib.sha256(raw).hexdigest() != reference:
            raise ContractError('product_coupling_saved_artifact_hash_mismatch')
        try:
            value = json.loads(raw)
        except (ValueError, TypeError) as error:
            raise ContractError('product_coupling_saved_json_invalid') from error
        if not isinstance(value, dict):
            raise ContractError('product_coupling_saved_object_required')
        return value

    def _validate_bindings(self, saved, request):
        """No scientific parsing/arithmetic: bind retained typed fields to selection."""
        e = saved['extraction']; args = request['arguments']; sheet = saved['sheet']
        validate_schema(e, product_coupling_extraction_schema()); validate_schema(sheet, product_coupling_sheet_schema())
        if (e['source_ref'] != saved['input_source_ref'] or e['artifact_ref'] != saved['input_artifact_ref']
                or e['source_kind'] != args['source_kind'] or e['source_refs'] != saved['direct_input_source_refs']
                or e['source_ref'] not in e['source_refs'] or len(set(e['source_refs'])) != len(e['source_refs'])
                or sheet['extraction'] != e or e['input_origins'] != [ORIGINS[args['source_kind']]]):
            raise ContractError('product_coupling_saved_extraction_mismatch')
        def witness(selected):
            source = self._native_provenance(request['scope'], selected['source_ref'])
            artifact = source['artifact_ref'] if selected['representation'] == 'original' else source.get('text_ref')
            if (artifact is None or selected['source_ref'] not in e['source_refs']
                    or selected['end'] - selected['start'] != len(selected['quote'].encode())):
                raise ContractError('product_coupling_saved_source_binding_mismatch')
            return {**deepcopy(selected), 'artifact_ref': artifact}
        def interpreted(selected):
            value = {'kind': 'source_interpretation', 'value': selected['value'],
                'witnesses': [witness(w) for w in selected['witnesses']]}
            spans = {(w['artifact_ref'], w['start'], w['end']) for w in value['witnesses']}
            required = 0 if selected['value'] == 'unknown' else 2 if selected['value'] == 'conflicting' else 1
            if len(spans) < required:
                raise ContractError('product_coupling_saved_interpretation_binding_mismatch')
            return value
        for name, selected in args['context'].items():
            expected = None if selected is None else {'value': selected['quote'], 'witness': witness(selected)}
            if e['context'][name] != expected:
                raise ContractError('product_coupling_saved_meaning_mismatch')
        for name, selected in args['relationships'].items():
            if e['relationships'][name] != interpreted(selected):
                raise ContractError('product_coupling_saved_relationship_mismatch')
        for role, selected in args['quantities'].items():
            item = e['quantities'][role]
            if (selected is None) != (item is None):
                raise ContractError('product_coupling_saved_quantity_mismatch')
            if selected is None:
                continue
            expected = {name: interpreted(selected[name]) for name in QUANTITY_MEANINGS}
            expected.update(quantity_label=None if selected['quantity_label'] is None else witness(selected['quantity_label']),
                physical_identity=None if selected['physical_identity'] is None else witness(selected['physical_identity']),
                dependency_witnesses=[witness(w) for w in selected['dependency_witnesses']])
            if any(item[name] != value for name, value in expected.items()):
                raise ContractError('product_coupling_saved_quantity_mismatch')
            if (selected['number'] is None) != (item['number'] is None) or (selected['unit'] is None) != (item['unit'] is None):
                raise ContractError('product_coupling_saved_quantity_mismatch')
            number = item['number']
            if number is not None:
                n = selected['number']; w = witness(n['witness']); a, b = n['number_start'], n['number_end']
                start, end = w['start']+len(w['quote'][:a].encode()), w['start']+len(w['quote'][:b].encode())
                key = identity('literature_measurement', {'artifact_ref': w['artifact_ref'], 'number_start': start, 'number_end': end})
                rep = number['representation_witness']
                if (number['selector'] != {**n, 'witness': w} or not 0 <= a < b <= len(w['quote'])
                        or number['raw_number'] != w['quote'][a:b] or number['measurement_key'] != key
                        or number['number_start_bytes'] != start or number['number_end_bytes'] != end
                        or number['origin'] != ORIGINS[args['source_kind']] or rep['artifact_ref'] != w['artifact_ref']
                        or rep['source_ref'] != w['source_ref'] or rep['representation'] != w['representation']
                        or not rep['start'] <= start < end <= rep['end']
                        or rep['quote'].encode()[start-rep['start']:end-rep['start']] != number['raw_number'].encode()):
                    raise ContractError('product_coupling_saved_number_binding_mismatch')
            if item['unit'] is not None and (item['unit']['witness'] != witness(selected['unit'])
                    or item['unit']['raw_unit'] != selected['unit']['quote']):
                raise ContractError('product_coupling_saved_unit_binding_mismatch')
            span_key = lambda w: identity('physical_source_span', {k: w[k] for k in ('artifact_ref', 'start', 'end')})
            deps = list(dict.fromkeys(([number['measurement_key']] if number else []) + [span_key(w) for w in item['dependency_witnesses']]))
            if item['dependency_keys'] != deps or item['physical_identity_key'] != (None if item['physical_identity'] is None else span_key(item['physical_identity'])):
                raise ContractError('product_coupling_saved_dependency_mismatch')
            cell_name = {'product': 'reported_product_activity', 'cofactor': 'reported_cofactor_activity', 'reported_coupling': 'reported_coupling_percent'}[role]
            cell = sheet['cells'][cell_name]
            if (cell['source_value'] != (None if number is None else number['native_value'])
                    or cell['source_exact_value'] != (None if number is None else number['native_exact_value'])
                    or cell['source_unit'] != (None if item['unit'] is None else item['unit']['raw_unit'])
                    or cell['native_measurement_semantics'] != item['measurement_semantics']['value']):
                raise ContractError('product_coupling_saved_native_binding_mismatch')
            available = (number is not None and number['capability_reason'] is None
                and item['unit'] is not None and item['unit']['unavailable_reason'] is None)
            if (cell['value'] != (item['canonical_value'] if available else None)
                    or cell['exact_value'] != (item['canonical_exact_value'] if available else None)
                    or cell['unit'] != item['canonical_unit'] or cell['input_measurement_keys'] != item['dependency_keys']):
                raise ContractError('product_coupling_saved_native_binding_mismatch')
        nu = e['nu_cofactor_per_product']; selected_nu = args['nu_cofactor_per_product']
        expected_nu = {**selected_nu, 'witnesses': [witness(w) for w in selected_nu['witnesses']]}
        spans = sorted({(w['artifact_ref'], w['start'], w['end']) for w in expected_nu['witnesses']})
        model = None if nu['exact_value'] is None else identity('product_coupling_stoichiometric_model',
            {'direction': nu['direction'], 'status': nu['status'], 'exact_value': nu['exact_value'],
             'witnesses': [{'artifact_ref': a, 'start': s, 'end': z} for a, s, z in spans]})
        if nu != {**expected_nu, 'model_key': model}:
            raise ContractError('product_coupling_saved_model_binding_mismatch')
        if ((nu['status'] == 'unknown' and nu['exact_value'] is not None)
                or nu['status'] in ('fixed_model', 'uncertain_model') and nu['exact_value'] is None
                or len(spans) < (0 if nu['status'] == 'unknown' else 2 if nu['status'] == 'conflicting' else 1)):
            raise ContractError('product_coupling_saved_model_binding_mismatch')
        covariance = e['covariance']; cov_ref = args['covariance_source_ref']
        if (covariance['source_ref'] != cov_ref or cov_ref is not None and
                (cov_ref not in e['source_refs']
                 or covariance['artifact_ref'] != saved['source_metadata'][cov_ref]['artifact_ref'])):
            raise ContractError('product_coupling_saved_covariance_binding_mismatch')
        if covariance['status'].startswith('valid_'):
            owners = [e['quantities'][role]['number']['measurement_key'] for role in ('product', 'cofactor')]
            if (covariance['measurement_keys'] != owners or covariance['units'] != ['per_min', 'per_min']
                    or covariance['basis'] != 'joint_covariance_of_selected_rate_estimates'
                    or covariance['status'] != 'valid_' + covariance['variance_status']
                    or covariance['unavailable_reason'] is not None):
                raise ContractError('product_coupling_saved_covariance_binding_mismatch')
        expected_locations = _locations(e)
        if cov_ref is not None:
            size = self.store.get(covariance['artifact_ref'])['size']
            if size > 0:
                expected_locations.append({'source_ref': cov_ref, 'artifact_ref': covariance['artifact_ref'],
                    'representation': 'original', 'start': 0, 'end': size})
        if saved['numerical_scope_locations'] != expected_locations:
            raise ContractError('product_coupling_saved_scope_locations_mismatch')
        def typed_numbers(value):
            if isinstance(value, dict):
                if set(value) == {'numerator', 'denominator'}:
                    validate_schema(value, _exact_schema())
                for child in value.values():
                    typed_numbers(child)
            elif isinstance(value, list):
                for child in value:
                    typed_numbers(child)
            elif isinstance(value, float) and not math.isfinite(value):
                raise ContractError('product_coupling_saved_nonfinite_number')
        typed_numbers(e); typed_numbers(sheet['cells'])
        if (sheet['cells']['reconstructed_product_activity']['contribution_key'] !=
                sheet['cells']['reported_product_activity']['contribution_key']
                and e['quantities']['product'] is not None and e['quantities']['product']['number'] is not None):
            raise ContractError('product_coupling_saved_contribution_mismatch')
        for name, cell in sheet['cells'].items():
            if cell['formula'] != FORMULAS[name]:
                raise ContractError('product_coupling_saved_formula_binding_mismatch')
            if name not in ('reported_product_activity', 'reported_cofactor_activity', 'reported_coupling_percent') and any(
                    cell[k] is not None for k in ('source_value', 'source_exact_value', 'source_unit', 'native_measurement_semantics')):
                raise ContractError('product_coupling_saved_derived_native_expansion')

    def read(self, reference):
        source = self.store.get(reference)
        value = {k: v for k, v in source.items() if k not in ('id', 'record_type', 'origin')}
        if (source.get('record_type') != 'source' or source.get('origin') != 'tool' or source.get('provider') != PROVIDER
                or source.get('version') != VERSION or identity('source', {'origin': 'tool', 'record': value}) != reference):
            raise ContractError('literature_product_coupling_sheet_required')
        request = self._json(source['request_ref'])
        if (set(request) != {'operation_key', 'scope', 'arguments', 'components', 'role', 'assignment'}
                or not all(isinstance(request[f], str) and request[f] for f in ('operation_key', 'role'))
                or request['components'] != request['assignment'].get(REQUESTED, [])):
            raise ContractError('product_coupling_saved_request_mismatch')
        validate_schema(request['arguments'], product_coupling_population_schema()); self._components(request['components'])
        self._native_provenance(request['scope'], reference)
        saved = self._json(source['artifact_ref'])
        original_keys = {'version', 'input_source_ref', 'input_artifact_ref', 'selection', 'direct_input_source_refs',
            'input_source_refs', 'source_metadata', 'numerical_scope_locations', 'extraction', 'sheet'}
        _projection_policy(saved)
        if (set(saved) not in (original_keys, original_keys | {'projection_version'})
                or saved['version'] != VERSION or saved['selection'] != request['arguments']
                or saved['input_source_ref'] != request['arguments']['source_ref'] or source['text_ref'] != source['artifact_ref']
                or saved['input_source_refs'] != source['parent_source_refs']
                or self._ancestors(request['scope'], saved['direct_input_source_refs']) != saved['input_source_refs']
                or set(saved['source_metadata']) != set(saved['input_source_refs'])
                or any(canonical(self._native_provenance(request['scope'], ref)) != canonical(row) for ref, row in saved['source_metadata'].items())
                or self.store.get(saved['input_source_ref'])['artifact_ref'] != saved['input_artifact_ref']):
            raise ContractError('product_coupling_saved_source_mismatch')
        self._validate_bindings(saved, request)
        rows = _project_saved(saved, reference, request['components']); validate_schema(rows, product_coupling_cells_schema())
        return saved

    def project_cells(self, sheet_refs, *, components=None):
        selected = None if components is None else self._components(components); rows = []
        for ref in dict.fromkeys(sheet_refs):

            saved = self.read(ref); requested = self._json(self.store.get(ref)['request_ref'])['components']
            if selected is not None and any(name not in requested for name in selected):
                raise ContractError('product_coupling_component_not_selected')
            rows.extend(_project_saved(saved, ref, requested if selected is None else selected))
        return rows

    def validate_returned_values(self, cells):
        validate_schema(cells, product_coupling_cells_schema()); seen = set()
        for row in cells:
            key = row['sheet_ref'], row['component']
            if key in seen:
                raise ContractError('duplicate_product_coupling_return_cell')
            seen.add(key)
            expected = self.project_cells([row['sheet_ref']], components=[row['component']])
            if len(expected) != 1 or canonical(row) != canonical(expected[0]):
                raise ContractError('product_coupling_return_differs_from_saved_cells')

    def fact_cells(self, context, sheet_refs, *, components):
        refs = list(dict.fromkeys(sheet_refs)); selected = self._components(components)
        if self.store.reference_subset(refs, plain(context.scope)) != refs:
            raise ContractError('literature_source_outside_scope')
        result = []
        for ref in refs:
            requested = self._json(self.store.get(ref)['request_ref'])['components']
            result.extend(self.project_cells([ref], components=[name for name in requested if name in selected]))
        return result


    def selected_sheet_refs(self, context):
        refs = self.held_sheet_refs()
        for ref in refs:
            self.read(ref)
        return refs

    def owned_sheet_refs(self, context):
        return self.selected_sheet_refs(context)

    def available_sheet_refs(self, context):
        return self.selected_sheet_refs(context)

    def has_work(self, context):
        return bool(self.available_sheet_refs(context))

    @staticmethod
    def cell_record_refs(cells):
        result = []
        def visit(value):
            if isinstance(value, dict):
                for name, child in value.items():
                    if name.endswith('_ref') and isinstance(child, str) and child.startswith(('source_', 'artifact_')):
                        result.append(child)
                    elif name in ('source_scope',):
                        result.extend(child)
                    else:
                        visit(child)
            elif isinstance(value, (list, tuple)):
                for child in value:
                    visit(child)
        visit(cells)
        return list(dict.fromkeys(result))


__all__ = ['LiteratureProductCouplingRepository', 'product_coupling_cells_schema',
    'PROVIDER', 'VERSION', 'NAMESPACE', 'REQUESTED', 'VIEW', 'COMPONENTS', 'SCOPE']
