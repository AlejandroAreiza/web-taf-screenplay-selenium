from __future__ import annotations

from screenplay.abilities import BrowseTheWeb
from screenplay.actor import Actor
from screenplay.interfaces import Question
from screenplay.ui import UIElement


class IsDisplayed(Question[bool]):
    def __init__(self, element: UIElement) -> None:
        self.element = element

    @classmethod
    def the(cls, element: UIElement) -> IsDisplayed:
        return cls(element)

    def __str__(self) -> str:
        return f"whether {self.element} is displayed"

    def answered_by(self, actor: Actor) -> bool:
        return actor.ability_to(BrowseTheWeb).soft_find(self.element) is not None
