"""CLI entry points for HorizonScout prompts."""
from __future__ import annotations

import argparse
from typing import Iterable, Sequence

from .core import PromptAgenda


def runner(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Spin up a short HorizonScout prompt generator session."
    )
    parser.add_argument("-s", "--seed", type=int, help="Lock the RNG for repeatable rolls.")
    parser.add_argument(
        "-a",
        "--action",
        type=str,
        help="Override the action line if something specific is on your mind.",
    )
    parser.add_argument(
        "-c",
        "--count",
        type=int,
        default=1,
        help="How many prompts to print before stopping.",
    )
    parser.add_argument(
        "-n",
        "--note",
        action="store_true",
        help="Show a condensed headline for the prompt too.",
    )
    args = parser.parse_args(argv)

    agenda = PromptAgenda(seed=args.seed)

    for index in range(args.count):
        prompt = agenda.next_prompt(action_override=args.action)
        print(agenda.format_prompt(prompt))
        if args.note:
            print("Note:", agenda.quick_note())
        if index < args.count - 1:
            print("-" * 42)


if __name__ == "__main__":
    runner()
