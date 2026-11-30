import pytest

from screenplay.actor import Actor
from screenplay.questions.api.the_balance import TheBalance
from screenplay.questions.ui import ThePageTitle
from screenplay.questions.ui.the_text import TheText
from screenplay.ui.header import Header


class TestSmoke:
    @pytest.mark.smoke
    def test_verify_title_is_displayed_when_navigating_to_the_app(self, player: Actor):
        player.asserts(ThePageTitle(), "Sports Betting QA")

    @pytest.mark.smoke
    def test_verify_correct_balance_is_displayed_when_reset_the_balance_is_applied(
        self, player: Actor
    ):
        reset_balance = player.asks_for(TheBalance()).balance

        player.asserts(TheText.of(Header.BALANCE), f"Balance: €{reset_balance:.2f}")
