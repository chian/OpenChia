"""``/model <name> --reasoning <level>`` — one request carries a model pick AND its effort.

The parser is the single owner (openchia_cli.model_switch.parse_model_switch_args); the CLI and
TUI-gateway commit steps apply the effort AFTER the agent swap, because ``agent.switch_model``
re-resolves ``reasoning_config`` from config.yaml and would clobber an earlier write.
"""

from types import SimpleNamespace

from openchia_cli.model_switch import (
    MODEL_SWITCH_ERR_BAD_REASONING,
    ModelSwitchResult,
    parse_model_switch_args,
)


def test_reasoning_flag_rides_with_the_pick_and_validates():
    req = parse_model_switch_args("sonnet --provider anthropic --reasoning high --session")
    assert req.target == "sonnet"
    assert req.explicit_provider == "anthropic"
    assert req.reasoning_effort == "high"
    assert req.scope == "session"
    assert req.errors == ()

    bad = parse_model_switch_args("sonnet --reasoning turbo")
    assert MODEL_SWITCH_ERR_BAD_REASONING in bad.errors
    # Unicode dash normalization (Telegram/iOS) covers the new flag too.
    assert parse_model_switch_args("sonnet \u2014reasoning low").reasoning_effort == "low"


