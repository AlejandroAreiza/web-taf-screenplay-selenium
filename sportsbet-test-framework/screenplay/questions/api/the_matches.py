from __future__ import annotations

from datetime import date

from pydantic import TypeAdapter

from config.endpoints import Endpoints
from screenplay.actions.api import Get
from screenplay.actor import Actor
from screenplay.interfaces import Question
from screenplay.models.match import Match


class TheMatches(Question[list[Match]]):
    def __init__(self) -> None:
        self.only_upcoming = False

    def upcoming(self) -> TheMatches:
        self.only_upcoming = True
        return self

    def __str__(self) -> str:
        return "the upcoming matches" if self.only_upcoming else "the matches"

    def answered_by(self, actor: Actor) -> list[Match]:
        response = actor.attempts_to(Get.resource(Endpoints.MATCHES))
        response.raise_for_status()
        matches = TypeAdapter(list[Match]).validate_json(response.content)
        if self.only_upcoming:
            today = date.today().isoformat()
            matches = [match for match in matches if match.kickoffDate >= today]
        return matches
