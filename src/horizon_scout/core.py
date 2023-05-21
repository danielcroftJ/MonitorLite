"""Logic to turn the HorizonScout data into usable prompts."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional
import random

from .data import ACTIONS, CHANNELS, DATA_FEEDS, INTENSITIES, THEMES


@dataclass
class PromptAgenda:
    """Generator object that keeps a random seed around for repeatability."""

    seed: Optional[int] = None
    rng: random.Random = field(init=False)
    last_prompt: Optional[Dict[str, str]] = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.rng = random.Random(self.seed)

    def next_prompt(self, action_override: Optional[str] = None) -> Dict[str, str]:
        """Roll a new set of pieces to shape a micro-experiment idea."""
        theme = self.rng.choice(THEMES)
        channel = self.rng.choice(CHANNELS)
        intensity = self.rng.choice(INTENSITIES)
        action = action_override or self.rng.choice(ACTIONS)
        feed = self.rng.choice(DATA_FEEDS)
        prompt = {
            "theme": theme,
            "channel": channel,
            "intensity": intensity,
            "action": action,
            "feed": feed,
        }
        self.last_prompt = prompt
        return prompt

    def format_prompt(self, prompt: Optional[Dict[str, str]] = None) -> str:
        """Render a human-readable version of the latest prompt."""
        prompt = prompt or self.last_prompt or self.next_prompt()
        return (
            f"Theme: {prompt['theme']}\n"
            f"Channel: {prompt['channel']} + {prompt['feed']}\n"
            f"Intensity: {prompt['intensity']}\n"
            f"TODO: {prompt['action']}"
        )

    def quick_note(self, titles: Optional[str] = None) -> str:
        """Add a quick headline for the idea."""
        prompt = self.last_prompt or self.next_prompt()
        prefix = titles or prompt["theme"].title()
        return f"{prefix} | {prompt['action']} ({prompt['channel']})"
