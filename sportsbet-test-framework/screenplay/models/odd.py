from dataclasses import dataclass


@dataclass
class Odds:
    home: float
    draw: float
    away: float
