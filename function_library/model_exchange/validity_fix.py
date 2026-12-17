"""The validity fix of a model's answer (the owner, 2026-11-27: "a fix for a bad answer is different than a decision
gate. that's merely a return for fix judge or a fixing LLM call. That is allowed as part of task.py (which should have
an LLM call to make sure commands are valid)").

An episode's ``action`` calls ``valid_answer`` when the answer cannot be made into a command at all: it does not fit the schema
it was asked in, or it names what does not exist. The fixing call shows the model its own answer and what is invalid
in it, and asks for the same command in a valid form. Nothing here judges the choice: whether a valid command is worth
taking, is a repeat or comes in the wrong order is the model's decision and is never looked at here."""
from jsonschema import Draft202012Validator

from method_loop import episode_model

from function_library.model_exchange.strict_output import decode_strict_output, strict_output_schema

FIX_INSTRUCTIONS = (
    'Your answer could not be made into a command. `your_answers` are the answers you gave, the latest last; `invalid` '
    'lists what is wrong with the form of the latest (`at`: where in the answer, `rule`: what it must satisfy, `choose_from`: the values that exist, when '
    'there are such). Give the SAME command again in a valid form. Do not choose a different action: repair only '
    'what `invalid` names.')


def form_problems(answer, schema):
    """Where ``answer`` does not fit ``schema``: one row per fault, ``{'at': [path], 'rule': the schema keyword it
    breaks}``, in a fixed order; empty when it fits."""
    return [{'at': [str(part) for part in error.absolute_path], 'rule': str(error.validator)}
            for error in sorted(Draft202012Validator(schema).iter_errors(answer),
                                key=lambda error: ([str(part) for part in error.absolute_path], str(error.validator)))]


def missing(at, value, existing):
    """One row for a value the answer names at ``at`` that does not exist: ``existing`` are the values that do."""
    return {'at': list(at), 'rule': 'names_what_does_not_exist', 'named': value, 'choose_from': sorted(existing)}


FORM_FIX_INSTRUCTIONS = (
    'The form you filled cannot be used as it is. `asked` is what you were asked with; `your_answers` are the forms you '
    'gave, the latest last; `invalid` lists what is wrong with the latest (`at`: where in the form, `rule`: what it must '
    'satisfy, `choose_from`: the values that exist, when there are such). Fill the form again with the SAME content in '
    'a valid form: repair only what `invalid` names.')


TRANSPORT = {'open_records_as_text': True, 'argument_transport_error': 'tool_argument_transport_unsupported'}


def _provider_form(schema):
    """``schema`` as the decision call's transport sends it to the provider's strict output."""
    return strict_output_schema(schema, **TRANSPORT)


def _asked(model, use, instructions, context, schema):
    """The model's answer to ``schema`` decoded back to the shape of the original ``schema``."""
    return decode_strict_output(model.ask(use, instructions, context, _provider_form(schema)), schema, **TRANSPORT)


def filled_form(use, instructions, context, schema, problems):
    """The form of a message, filled by the model of the Episode whose message file calls this (the owner, 2026-11-27:
    "An LLM converts into a JSON form ... that [the receiver's code] can use programmatically"). ``use`` names the
    call in the configuration's routing; ``schema`` is the form (every property required); ``problems(answer)`` gives
    the message's own rows for what a form that fits the schema names that does not exist or cannot be (rows as
    ``missing`` makes them). While the answer does not fit, the same model is asked for a valid form of the same
    content, shown every answer it gave so far. The check judges the form only, never what was chosen."""
    model, tried = episode_model(), []
    answer = _asked(model, use, instructions, context, schema)
    while True:
        invalid = form_problems(answer, schema) or problems(answer)
        if not invalid:
            return answer
        tried.append(answer)
        answer = _asked(model, use, FORM_FIX_INSTRUCTIONS,
                        {'asked': {'instructions': instructions, 'context': context},
                         'your_answers': list(tried), 'invalid': invalid}, schema)


def valid_answer(use, answer, schema, problems):
    """``answer``, the model's answer to a decision asked with ``schema``, in a valid form: while it does not fit
    ``schema`` or ``problems(answer)`` gives rows (what it names that does not exist or cannot be, rows as ``missing``
    makes them), the Episode's model is asked for the SAME command in a valid form, shown every answer it gave so far.
    Called by the task's ``action`` itself; the check judges the form only, never what was chosen."""
    model, tried = episode_model(), []
    while True:
        invalid = form_problems(answer, schema) or problems(answer)
        if not invalid:
            return answer
        tried.append(answer)
        answer = _asked(model, use, FIX_INSTRUCTIONS, {'your_answers': list(tried), 'invalid': invalid}, schema)
