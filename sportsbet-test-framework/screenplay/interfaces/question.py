from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from screenplay.actor import Actor


class Question[T](ABC):
    @abstractmethod
    def answered_by(self, actor: Actor) -> T: ...

    def __str__(self) -> str:
        return type(self).__name__
