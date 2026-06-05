"""Absolute national-team strength anchor.

The old model derived team strength only from goals/assists that players
scored *in their own national-team matches*. That makes weak teams that pad
stats against weak opposition look as strong as elite teams. To put every
national team on a single comparable scale we anchor each team with an
approximate World-Football-Elo rating.

``team_factor`` returns a value in [0, 1] used as an absolute baseline in the
prediction, guaranteeing that a stronger nation (e.g. Germany ~1930) outranks
a weaker one (e.g. Curacao ~1630) regardless of squad call-ups.
"""

# Approximate World Football Elo ratings (relative ordering is what matters).
# Keyed by the team_name values used in players.db.
TEAM_ELO = {
    "Argentina": 2105,
    "France": 2055,
    "Spain": 2045,
    "Brazil": 2020,
    "England": 1985,
    "Portugal": 1980,
    "Netherlands": 1965,
    "Germany": 1930,
    "Croatia": 1900,
    "Belgium": 1895,
    "Uruguay": 1895,
    "Colombia": 1880,
    "Morocco": 1860,
    "Japan": 1845,
    "Switzerland": 1835,
    "Ecuador": 1820,
    "Iran": 1815,
    "Austria": 1810,
    "USA": 1805,
    "Mexico": 1800,
    "Senegal": 1800,
    "Norway": 1800,
    "Turkey": 1795,
    "South Korea": 1790,
    "Algeria": 1780,
    "Czech Republic": 1780,
    "Paraguay": 1765,
    "Ivory Coast": 1760,
    "Sweden": 1760,
    "Scotland": 1755,
    "Canada": 1750,
    "Egypt": 1750,
    "Bosnia and Herzegovina": 1740,
    "Ghana": 1730,
    "DR Congo": 1720,
    "Australia": 1715,
    "South Africa": 1700,
    "Tunisia": 1690,
    "Cape Verde": 1685,
    "Qatar": 1680,
    "Saudi Arabia": 1680,
    "Uzbekistan": 1675,
    "Curacao": 1630,
    "Iraq": 1650,
    "New Zealand": 1610,
    "Haiti": 1600,
}

ELO_FLOOR = 1550.0   # below this -> factor 0
ELO_CEIL = 2120.0    # at/above this -> factor 1
DEFAULT_ELO = 1650.0


def get_team_elo(team_name):
    return TEAM_ELO.get(team_name, DEFAULT_ELO)


def team_factor(team_name):
    """Normalize a team's Elo to [0, 1]."""
    elo = get_team_elo(team_name)
    factor = (elo - ELO_FLOOR) / (ELO_CEIL - ELO_FLOOR)
    return max(0.0, min(1.0, factor))
