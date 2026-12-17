"""Regression: a firewall's refusing page is quoted whole, never cut to its first words."""

from gpal.episodic_workflow.episode_support.model_asking import firewall_refusal


def test_a_block_page_without_a_title_is_quoted_whole_with_its_markup_taken_out():
    words = [f"word{number}" for number in range(300)]
    page = "<html><body><p>" + " ".join(words[:150]) + "</p><div>" + " ".join(words[150:]) + "</div></body></html>"

    refused = firewall_refusal(f"ModelCallFailed: the model service replied HTTP 403: {page}")

    assert refused is not None and " ".join(words) in refused and "<" not in refused.split("page of its own")[1]
