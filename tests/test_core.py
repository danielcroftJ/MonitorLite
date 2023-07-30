"""Simple sanity checks for PromptAgenda."""
from horizon_scout.core import PromptAgenda


def test_seed_stability() -> None:
    agenda = PromptAgenda(seed=4242)
    first_prompt = agenda.next_prompt()

    agenda = PromptAgenda(seed=4242)
    second_prompt = agenda.next_prompt()

    assert first_prompt == second_prompt


def test_format_contains_theme() -> None:
    agenda = PromptAgenda(seed=12)
    prompt = agenda.next_prompt()
    rendered = agenda.format_prompt(prompt)

    assert prompt["theme"] in rendered
