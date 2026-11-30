from dataclasses import dataclass

from screenplay.models.odd import Odds


@dataclass
class Match:
    id: str
    competition: str
    kickoffDate: str
    homeTeam: str
    awayTeam: str
    odds: Odds
