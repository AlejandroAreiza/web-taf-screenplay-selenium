from pydantic import TypeAdapter

from config.endpoints import Endpoints
from screenplay.actions.api import Get
from screenplay.actor import Actor
from screenplay.interfaces import Question
from screenplay.models.balance import Balance


class TheBalance(Question[Balance]):
    def __str__(self) -> str:
        return "the balance in the API"

    def answered_by(self, actor: Actor) -> Balance:
        response = actor.attempts_to(Get.resource(Endpoints.BALANCE))
        response.raise_for_status()
        return TypeAdapter(Balance).validate_json(response.content)
