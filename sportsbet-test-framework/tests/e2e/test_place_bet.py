import pytest

from screenplay.actions.ui import Click
from screenplay.actor import Actor
from screenplay.models import Balance, Selection
from screenplay.questions.api import TheBalance, TheMatches
from screenplay.questions.ui import IsDisplayed, IsEnabled, TheText
from screenplay.steps.ui import PlaceBet
from screenplay.ui import BetSlip, Header, Receipt


class TestPlaceBet:
    """TC-01: a user can place a valid single bet on an upcoming match through the UI.
    Why this test: It is the core money flow and the main user journey.
    It checks every step a user sees (bet slip, stake, Place Bet, receipt, balance),
    so one test protects the most business value. It catches 3 Critical/High bugs.
    """

    @pytest.mark.regression
    @pytest.mark.ui
    def test_place_a_valid_single_bet_on_an_upcoming_match(self, player: Actor):
        initial_balance = player.asks_for(TheBalance()).balance
        first_upcoming_match = player.asks_for(TheMatches().upcoming())[0]
        selection = Selection.HOME
        odds = getattr(first_upcoming_match.odds, selection.key)
        stake = 100
        match_name = f"{first_upcoming_match.homeTeam} vs {first_upcoming_match.awayTeam}"
        potential_payout = f"€{stake * odds:.2f}"

        player.asserts_soft(TheText.of(Header.BALANCE), f"Balance: €{initial_balance:.2f}")

        player.attempts_to(PlaceBet().on_match(first_upcoming_match).with_selection(selection))
        player.asserts_soft(TheText.of(BetSlip.SELECTION_COUNT), "1")
        player.asserts_soft(TheText.of(BetSlip.MATCH), match_name)
        player.asserts_soft(TheText.of(BetSlip.SELECTION), f"Match Winner: {selection.label}")
        player.asserts_soft(TheText.of(BetSlip.ODDS), f"Odds: {odds:.2f}")
        player.asserts_soft(IsDisplayed.the(BetSlip.PLACE_BET_BUTTON), True)
        player.asserts_soft(IsEnabled.the(BetSlip.PLACE_BET_BUTTON), False)

        player.attempts_to(PlaceBet().with_stake(stake))
        player.asserts(IsEnabled.the(BetSlip.PLACE_BET_BUTTON), True)
        player.asserts(TheText.of(BetSlip.TOTAL_STAKE), f"€{stake:.2f}")
        player.asserts(TheText.of(BetSlip.POTENTIAL_PAYOUT), potential_payout)

        player.attempts_to(PlaceBet().confirm())
        player.asserts_soft(TheText.of(BetSlip.PLACE_BET_BUTTON), "PLACING...")
        player.asserts_soft(TheText.of(Receipt.MATCH), match_name)
        player.asserts_soft(TheText.of(Receipt.STAKE), f"€{stake:.2f}")
        player.asserts_soft(TheText.of(Receipt.ODDS), f"{odds:.2f}")
        player.asserts_soft(TheText.of(Receipt.POTENTIAL_PAYOUT), potential_payout)

        player.attempts_to(Click.on(Receipt.CLOSE))
        player.asserts_soft(TheText.of(BetSlip.SELECTION_COUNT), "0")
        player.asserts_soft(TheText.of(Header.BALANCE), f"Balance: €{initial_balance - stake:.2f}")

    @pytest.mark.regression
    @pytest.mark.ui
    def test_verify_app_rejects_when_the_stake_exceeds_the_available_balance(self, player: Actor):
        initial_balance = player.asks_for(TheBalance()).balance
        first_upcoming_match = player.asks_for(TheMatches().upcoming())[0]
        selection = Selection.AWAY
        stake = 100
        remaining_balance = initial_balance - stake

        player.attempts_to(
            PlaceBet().on_match(first_upcoming_match).with_selection(selection).with_stake(stake),
            PlaceBet().confirm(),
            Click.on(Receipt.CLOSE),
        )
        player.asserts_soft(TheBalance(), Balance(balance=remaining_balance, currency="EUR"))
        player.asserts_soft(TheText.of(Header.BALANCE), f"Balance: €{remaining_balance:.2f}")

        player.attempts_to(
            PlaceBet().on_match(first_upcoming_match).with_selection(selection).with_stake(stake)
        )
        player.asserts_soft(IsDisplayed.the(BetSlip.PLACE_BET_BUTTON), True)
        player.asserts_soft(IsEnabled.the(BetSlip.PLACE_BET_BUTTON), False)
        player.asserts_soft(TheBalance(), Balance(balance=remaining_balance, currency="EUR"))
        player.asserts(IsDisplayed.the(BetSlip.STAKE_WARNING), True)
