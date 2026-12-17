"""A101 closed typed parent forms, adapted from the supplied method_loop boundary.

This module adapts domain string types and reference validation; it never assesses science.
Recorded fields bind to facts instead of asking a second model to compose them.
"""
from __future__ import annotations

import ast
from collections.abc import Mapping
from functools import lru_cache
import json
import math
import re
from typing import Callable

from jsonschema import Draft202012Validator, SchemaError


class ReportBoundaryError(ValueError):
    def __init__(self, message: str, *, code="invalid_form", field=None):
        super().__init__(message)
        self.diagnostic = {"category": "report_format", "code": code, "field": field}


CODE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.:+/\-]{0,127}$")
UNITS = {"dimensionless", "fraction", "percent", "count", "nt", "aa", "bits", "seconds", "bytes"}
REFERENCE_FORMATS = {"reference", "identifier", "accession"}
FORMATS = REFERENCE_FORMATS | {"unit", "mathematical_expression", "dna_sequence", "protein_sequence",
    "alignment_symbol", "alignment_strand"}
KEYWORDS = {"type", "properties", "required", "additionalProperties", "items", "minItems", "maxItems",
            "uniqueItems", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "enum", "const",
            "format", "description", "x-reference-namespace", "x-source"}
# Registered native fact sources whose values carry their own schema and validator.
_NATIVE_SOURCE_PREFIXES = ('execution.blast_utility_', 'execution.masking_')


def plain(value):
    if isinstance(value, Mapping):
        return {k: plain(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [plain(v) for v in value]
    return value


def _finite(value, path="report"):
    if isinstance(value, float) and not math.isfinite(value):
        raise ReportBoundaryError("Non-finite report number", code="nonfinite_number", field=path)
    if isinstance(value, Mapping):
        for key, child in value.items():
            _finite(child, f"{path}.{key}")
    elif isinstance(value, (list, tuple)):
        for i, child in enumerate(value):
            _finite(child, f"{path}[{i}]")


def _expression(value):
    try:
        tree = ast.parse(value, mode="eval")
    except (SyntaxError, ValueError):
        return False
    allowed = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Name, ast.Load, ast.Constant,
               ast.Call, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd)
    functions = {"sqrt", "sin", "cos", "exp", "log", "abs"}
    for node in ast.walk(tree):
        if not isinstance(node, allowed):
            return False
        if isinstance(node, ast.Constant) and (type(node.value) not in (int, float) or not math.isfinite(node.value)):
            return False
        if isinstance(node, ast.Call) and (not isinstance(node.func, ast.Name) or node.func.id not in functions or node.keywords):
            return False
    return True


def _schema_cacheable(value):
    """Only exact finite JSON content can use the compilation cache."""
    kind = type(value)
    if value is None or kind in (str, int, bool):
        return True
    if kind is float:
        return math.isfinite(value)
    if kind is dict:
        return all(type(key) is str and _schema_cacheable(child)
                   for key, child in value.items())
    if kind is list:
        return all(_schema_cacheable(child) for child in value)
    return False


@lru_cache(maxsize=128)
def _compiled_schema_content(content):
    # lru_cache retains successful calls only. This process-local grammar
    # verdict contains no payload, reference, possession or scientific fact.
    _compile_closed_schema(json.loads(content))


def validate_closed_schema(schema):
    """Compile a parent-chosen form and return its current detached tree."""
    schema = plain(schema)
    try:
        content = (json.dumps(schema, separators=(",", ":"), allow_nan=False).encode("utf-8")
                   if _schema_cacheable(schema) else None)
    except (ValueError, TypeError, OverflowError, RecursionError):
        content = None
    if content is None:
        return _compile_closed_schema(schema)
    try:
        _compiled_schema_content(content)
    except (ValueError, TypeError, OverflowError, RecursionError):
        # Preserve the original input's diagnostics, including unsupported
        # objects and failures that cannot be represented by the fast path.
        return _compile_closed_schema(schema)
    return schema


def _compile_closed_schema(schema):
    """Closed-form grammar plus exact registered facts; errors are never cached."""
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise ReportBoundaryError(exc.message, code='invalid_schema') from exc
    native_blast_sources = None
    standard_blast_sources = None
    masking_sources = None
    blast_utility_sources = None

    def check(node, path, depth=0):
        nonlocal native_blast_sources, standard_blast_sources
        nonlocal masking_sources, blast_utility_sources
        source = node.get('x-source') if isinstance(node, dict) else None
        if isinstance(source, str) and source.startswith('execution.blast_utility_'):
            if depth != 1:
                raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
            if blast_utility_sources is None:
                from function_library.readers.sequence_homology_evidence_blast_utility_result_views import (
                    blast_utility_fact_sources,
                )
                blast_utility_sources = {key: value['report_schema'] for key, value in blast_utility_fact_sources().items()}
            expected = blast_utility_sources.get(source)
            if expected is None or not _schema_cacheable(node) or json.dumps(node, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
                raise ReportBoundaryError(f'{path}: BLAST utility fact schema must match its registered source', code='invalid_schema')
            return
        if isinstance(source, str) and source.startswith('execution.masking_'):
            if depth != 1:
                raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
            if masking_sources is None:
                from function_library.readers.sequence_homology_evidence_sequence_masking_result_views import (
                    masking_fact_sources,
                )
                masking_sources = masking_fact_sources()
            expected = masking_sources.get(source, {}).get('report_schema')
            if expected is None or not _schema_cacheable(node) or json.dumps(node, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
                raise ReportBoundaryError(f'{path}: masking fact schema must match its registered source', code='invalid_schema')
            return
        if source == 'uniprot_selected_returns':
            if depth != 1:
                raise ReportBoundaryError('UniProt facts require a whole top-level field', code='uniprot_original_schema_conflict', field=path)
            from function_library.forms.uniprot_return_contracts import (
                requested_uniprot_selection,
                UniProtReturnValidationError,
            )
            try:
                requested_uniprot_selection(schema)
            except UniProtReturnValidationError as error:
                field = error.field or path
                if field.startswith('selection'):
                    field = path + '.x-uniprot-selection' + field[len('selection'):]
                elif field.startswith('properties.'):
                    field = 'report.' + field[len('properties.'):]
                raise ReportBoundaryError('Invalid selected UniProt fact schema', code=error.code, field=field) from error
            return
        if source == 'bvbrc_minhash_calculation_diagnostics':
            if depth != 1:
                raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
            from function_library.readers.sequence_homology_evidence_bvbrc_minhash_views import minhash_fact_sources
            expected = minhash_fact_sources()[source]['report_schema']
            if not _schema_cacheable(node) or json.dumps(node, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
                raise ReportBoundaryError(f'{path}: MinHash diagnostic schema must match its registered source', code='invalid_schema')
            return
        if isinstance(source, str) and source.startswith('execution_blast_standard_database_'):
            if depth != 1:
                raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
            if standard_blast_sources is None:
                from function_library.readers.sequence_homology_evidence_native_blast_standard_database_result_views import (
                    standard_blast_database_fact_sources,
                )
                standard_blast_sources = standard_blast_database_fact_sources()
            expected = standard_blast_sources.get(source, {}).get('report_schema')
            if expected is None or not _schema_cacheable(node) or json.dumps(node, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
                raise ReportBoundaryError(f'{path}: native BLAST fact schema must match its registered source', code='invalid_schema')
            return
        if isinstance(source, str) and source.startswith('execution_blast_database_'):
            if depth != 1:
                raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
            if native_blast_sources is None:
                from function_library.readers.sequence_homology_evidence_native_blast_database_result_views import (
                    native_blast_database_fact_sources,
                )
                native_blast_sources = native_blast_database_fact_sources()
            expected = native_blast_sources.get(source, {}).get('report_schema')
            if expected is None or not _schema_cacheable(node) or json.dumps(node, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
                raise ReportBoundaryError(f'{path}: native BLAST fact schema must match its registered source', code='invalid_schema')
            return
        if not isinstance(node, dict) or set(node) - KEYWORDS:
            raise ReportBoundaryError(f'{path}: unsupported schema keyword', code='invalid_schema')
        declared = node.get('type')
        kinds = set(declared) if isinstance(declared, list) else {declared}
        if not kinds or len(kinds - {'null'}) > 1 or (not kinds <= {'object', 'array', 'number', 'integer', 'boolean', 'null', 'string'}):
            raise ReportBoundaryError(f'{path}: explicit single type required', code='invalid_schema')
        if 'object' in kinds:
            props = node.get('properties')
            if not isinstance(props, dict) or node.get('additionalProperties') is not False or set(node.get('required', [])) != set(props):
                raise ReportBoundaryError(f'{path}: fields must be explicit, required and closed', code='open_object')
            for name, child in props.items():
                if not CODE.fullmatch(name):
                    raise ReportBoundaryError(f'{path}: invalid field name', code='invalid_schema')
                check(child, path + '.' + name, depth + 1)
        elif 'array' in kinds:
            if 'items' not in node:
                raise ReportBoundaryError(f'{path}: arrays need item types', code='open_array')
            check(node['items'], path + '[]', depth + 1)
        elif 'string' in kinds:
            literals = node.get('enum', [node['const']] if 'const' in node else None)
            if literals is not None:
                if not literals or any((v is not None and (not isinstance(v, str) or not CODE.fullmatch(v)) for v in literals)):
                    raise ReportBoundaryError(f'{path}: string literals must be declared codes', code='unrestricted_string')
            elif node.get('format') not in FORMATS:
                raise ReportBoundaryError(f'{path}: strings need a declared semantic type', code='unrestricted_string')
        elif 'format' in node:
            raise ReportBoundaryError(f'{path}: format only applies to strings', code='invalid_schema')
        for literal in node.get('enum', [node['const']] if 'const' in node else []):
            if isinstance(literal, (dict, list)):
                raise ReportBoundaryError(f'{path}: composite constants cannot bypass fields', code='invalid_schema')
        if 'x-reference-namespace' in node and node.get('format') not in REFERENCE_FORMATS:
            raise ReportBoundaryError(f'{path}: reference namespace needs reference type', code='invalid_schema')
        if 'x-source' in node and (not isinstance(node['x-source'], str) or not CODE.fullmatch(node['x-source'])):
            raise ReportBoundaryError(f'{path}: fact source must be a registered key', code='invalid_schema')
        if 'x-source' in node and (path.count('.') != 1 or '[]' in path):
            raise ReportBoundaryError(f'{path}: fact bindings apply to whole top-level fields', code='invalid_schema')
    if not isinstance(schema, dict) or schema.get('type') != 'object':
        raise ReportBoundaryError('Report must be a closed object', code='invalid_schema')
    check(schema, 'report')
    _finite(schema)
    return schema


def validate_form(payload, schema, reference_resolver: Callable | None = None):
    schema = validate_closed_schema(schema)
    payload = plain(payload)
    for name, node in schema['properties'].items():
        if node.get('x-source') == 'uniprot_selected_returns' and isinstance(payload, dict) and (name in payload):
            from function_library.forms.uniprot_return_contracts import (
                validate_uniprot_selected_values,
                UniProtReturnValidationError,
            )
            try:
                validate_uniprot_selected_values(payload[name], selection=node['x-uniprot-selection'])
            except UniProtReturnValidationError as error:
                field = name + (error.field[len('value'):] if error.field and error.field.startswith('value') else '')
                raise ReportBoundaryError('Invalid selected UniProt facts', code=error.code, field=field) from error
    _finite(payload)
    parent_schema = schema
    native = {name: node for name, node in schema['properties'].items()
        if str(node.get('x-source', '')).startswith(_NATIVE_SOURCE_PREFIXES)}
    if native:
        parent_schema = {**schema, 'properties': dict(schema['properties'])}
        for name, node in native.items():
            if isinstance(payload, dict) and name in payload:
                if str(node.get('x-source', '')).startswith('execution.blast_utility_'):
                    from function_library.readers.sequence_homology_evidence_blast_utility_result_views import (
                        validate_blast_utility_fact_values,
                    )
                    try:
                        validate_blast_utility_fact_values(node['x-source'], payload[name])
                    except (ValueError, TypeError, OverflowError, RecursionError) as error:
                        raise ReportBoundaryError('Invalid recorded BLAST utility fact', code='invalid_form', field=name) from error
                else:
                    from function_library.readers.sequence_homology_evidence_sequence_masking_result_views import (
                        validate_masking_fact_values,
                    )
                    try:
                        validate_masking_fact_values(node['x-source'], payload[name])
                    except (ValueError, TypeError, OverflowError, RecursionError) as error:
                        raise ReportBoundaryError('Invalid recorded masking fact', code='invalid_form', field=name) from error
                errors = list(Draft202012Validator(node).iter_errors(payload[name]))
                if errors:
                    error = errors[0]
                    field = '.'.join((name, *map(str, error.absolute_path)))
                    raise ReportBoundaryError(error.message, code=error.validator, field=field)
            parent_schema['properties'][name] = {}
    errors = list(Draft202012Validator(parent_schema).iter_errors(payload))
    if errors:
        error = errors[0]
        raise ReportBoundaryError(error.message, code=error.validator, field='.'.join(map(str, error.absolute_path)))
    _validate_form_semantics(payload, schema, reference_resolver)
    return payload


def _validate_form_semantics(payload, schema, reference_resolver, *, path='report', resource=None):
    """Visit semantic annotations after Draft validation, within a local resource."""

    def visit(value, node, path, resource=None):
        if value is None or not isinstance(node, dict):
            return
        if str(node.get('x-source', '')).startswith(_NATIVE_SOURCE_PREFIXES):
            resource = node
        if resource is not None and '$ref' in node:
            pointer = node['$ref']
            if not isinstance(pointer, str) or not pointer.startswith('#/$defs/'):
                raise ReportBoundaryError(f'{path}: external native schema reference', code='invalid_schema', field=path)
            target = resource
            try:
                for token in pointer[2:].split('/'):
                    target = target[token.replace('~1', '/').replace('~0', '~')]
            except (KeyError, TypeError) as error:
                raise ReportBoundaryError(f'{path}: unresolved native schema reference', code='invalid_schema', field=path) from error
            visit(value, target, path, resource)

        def applies(branch):
            validator = Draft202012Validator(resource).evolve(schema=branch) if resource is not None else Draft202012Validator(branch)
            return validator.is_valid(value)
        for keyword in ('anyOf', 'oneOf'):
            for branch in node.get(keyword, []):
                if applies(branch):
                    visit(value, branch, path, resource)
        for branch in node.get('allOf', []):
            visit(value, branch, path, resource)
        if 'if' in node:
            selected = 'then' if applies(node['if']) else 'else'
            if selected in node:
                visit(value, node[selected], path, resource)
        if isinstance(value, dict):
            properties = node.get('properties', {})
            for key, child in value.items():
                if key in properties:
                    visit(child, properties[key], f'{path}.{key}', resource)
        elif isinstance(value, list):
            if 'x-unique-by' in node:
                seen = set()
                for i, child in enumerate(value):
                    identity = tuple((child[key] for key in node['x-unique-by']))
                    if identity in seen:
                        raise ReportBoundaryError(f'{path}[{i}]: duplicate recorded identity', code='duplicate_identity', field=f'{path}[{i}]')
                    seen.add(identity)
            prefix = node.get('prefixItems', [])
            for i, child in enumerate(value):
                if i < len(prefix):
                    visit(child, prefix[i], f'{path}[{i}]', resource)
                elif 'items' in node:
                    visit(child, node['items'], f'{path}[{i}]', resource)
        elif isinstance(value, str):
            kind = node.get('format')
            if kind in REFERENCE_FORMATS:
                if reference_resolver is None or not reference_resolver(value, node.get('x-reference-namespace')):
                    raise ReportBoundaryError(f'{path}: reference is unavailable at this boundary', code='unknown_reference', field=path)
            elif kind == 'unit' and value not in UNITS:
                raise ReportBoundaryError(f'{path}: unknown unit', code='unknown_unit', field=path)
            elif kind == 'mathematical_expression' and (not _expression(value)):
                raise ReportBoundaryError(f'{path}: invalid expression', code='invalid_expression', field=path)
            elif kind == 'dna_sequence' and (not re.fullmatch('[ACGTRYSWKMBDHVNacgtryswkmbdhvn]+', value)):
                raise ReportBoundaryError(f'{path}: invalid DNA sequence', code='invalid_sequence', field=path)
            elif kind == 'protein_sequence' and (not re.fullmatch('[ACDEFGHIKLMNPQRSTVWYBXZJUO*]+', value)):
                raise ReportBoundaryError(f'{path}: invalid protein sequence', code='invalid_sequence', field=path)
            elif kind == 'alignment_symbol' and (not re.fullmatch('[!-~]', value)):
                raise ReportBoundaryError(f'{path}: invalid alignment symbol', code='invalid_alignment_symbol', field=path)
            elif kind == 'alignment_strand' and value not in {'+', '-', 'unknown'}:
                raise ReportBoundaryError(f'{path}: invalid alignment strand', code='invalid_alignment_strand', field=path)
            elif kind == 'structure_identifier' and (not re.fullmatch('[!-~]+', value)):
                raise ReportBoundaryError(f'{path}: invalid structure identifier', code='invalid_structure_identifier', field=path)
            elif kind == 'structure_residue_number' and (not re.fullmatch('-?[0-9]+', value)):
                raise ReportBoundaryError(f'{path}: invalid structure residue number', code='invalid_structure_residue_number', field=path)
            elif kind == 'structure_insertion_code' and value != '' and (not re.fullmatch('[!-~]+', value)):
                raise ReportBoundaryError(f'{path}: invalid structure insertion code', code='invalid_structure_insertion_code', field=path)
    visit(payload, schema, path, resource)


def interpretation_schema(schema):
    """Recorded fields are not requested from a model."""
    schema = validate_closed_schema(schema)
    props = {name: node for name, node in schema["properties"].items() if "x-source" not in node}
    return {"type": "object", "additionalProperties": False, "properties": props, "required": list(props)}


def generation_schema(schema):
    schema = validate_closed_schema(schema)
    def translate(node):
        if not isinstance(node, dict):
            return node
        node = dict(node)
        if "properties" in node:
            node["properties"] = {name: translate(child) for name, child in node["properties"].items()}
        for keyword in ("anyOf", "oneOf", "allOf", "prefixItems"):
            if keyword in node:
                node[keyword] = [translate(child) for child in node[keyword]]
        for keyword in ("items", "not", "if", "then", "else"):
            if keyword in node:
                node[keyword] = translate(node[keyword])
        kind = node.pop("format", None)
        node.pop("x-reference-namespace", None)
        node.pop("x-source", None)
        node.pop("x-unique-by", None)
        node.pop("uniqueItems", None)
        if kind == "unit" and "enum" not in node:
            node["enum"] = sorted(UNITS) + ([None] if "null" in node.get("type", []) else [])
        if "const" in node:
            node["enum"] = [node.pop("const")]
        return node
    return translate(schema)


def form_with_facts(interpretations, schema, facts):
    schema = validate_closed_schema(schema)
    allowed = set(interpretation_schema(schema)["properties"])
    if not isinstance(interpretations, Mapping) or set(interpretations) != allowed:
        raise ReportBoundaryError("Interpretations must fill exactly the non-recorded fields", code="interpretation_fields")
    result = dict(interpretations)
    for name, node in schema["properties"].items():
        if "x-source" in node:
            key = node["x-source"]
            if key not in facts:
                raise ReportBoundaryError("Recorded fact source unavailable", code="unknown_fact", field=name)
            result[name] = plain(facts[key])
    return result


def reference_resolver(registry):
    """Create a resolver from live namespace -> actual semantic references."""
    def resolve(value, namespace=None):
        if namespace is not None:
            return value in registry.get(namespace, ())
        return any(value in values for values in registry.values())
    return resolve

