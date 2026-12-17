

def test_auth_credentials_choice_falls_back_to_numbered_prompt(monkeypatch):
    from openchia_cli import model_setup_flows_common as main_mod

    monkeypatch.setattr(
        "openchia_cli.setup._curses_prompt_choice",
        lambda title, choices, default, description=None: -1,
    )
    monkeypatch.setattr("builtins.input", lambda prompt="": "2")

    assert main_mod._prompt_auth_credentials_choice("Credentials:") == "reauth"
