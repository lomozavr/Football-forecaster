"""League-strength lookup for clubs.

The old pipeline left ``league_strength`` at a constant 0.7 for every player
(the club column had been filled with the player's own name, so the
club -> league mapping never matched). Now that real clubs are scraped from
Transfermarkt we can map club -> league -> strength.

Matching is done on a normalized club name (accent/punctuation/“FC”-token
insensitive) so that e.g. "Bayern Munich" and "FC Bayern Munich" both resolve.
Unknown clubs fall back to ``DEFAULT_STRENGTH`` (treated as a weak/unknown
league, which is the correct direction for obscure competitions).
"""
import re
import unicodedata

LEAGUE_STRENGTH = {
    "Premier League": 1.00,
    "La Liga": 0.96,
    "Bundesliga": 0.92,
    "Serie A": 0.90,
    "Ligue 1": 0.88,
    "Primeira Liga": 0.82,
    "Eredivisie": 0.80,
    "Brazilian Serie A": 0.80,
    "Argentine Primera Division": 0.78,
    "Saudi Pro League": 0.74,
    "Belgian Pro League": 0.74,
    "Super Lig": 0.74,
    "MLS": 0.72,
    "Liga MX": 0.72,
    "Scottish Premiership": 0.70,
    "Championship": 0.70,
    "Austrian Bundesliga": 0.68,
    "Swiss Super League": 0.68,
    "Greek Super League": 0.66,
    "Czech First League": 0.66,
    "J1 League": 0.66,
    "K League 1": 0.66,
    "Qatar Stars League": 0.64,
    "Croatian First League": 0.64,
    "Serbian SuperLiga": 0.62,
    "Ukrainian Premier League": 0.62,
    "UAE Pro League": 0.62,
    "Egyptian Premier League": 0.62,
    "South African Premier Division": 0.58,
}

DEFAULT_STRENGTH = 0.60

# Curated club -> league map. Keys are matched after normalization, so minor
# spelling variants ("Arsenal" / "Arsenal FC") all resolve to the same entry.
CLUB_TO_LEAGUE = {
    # Premier League
    "Manchester City": "Premier League", "Arsenal": "Premier League",
    "Liverpool": "Premier League", "Chelsea": "Premier League",
    "Manchester United": "Premier League", "Tottenham Hotspur": "Premier League",
    "Newcastle United": "Premier League", "Aston Villa": "Premier League",
    "Brighton & Hove Albion": "Premier League", "West Ham United": "Premier League",
    "Crystal Palace": "Premier League", "Everton": "Premier League",
    "Fulham": "Premier League", "Brentford": "Premier League",
    "Nottingham Forest": "Premier League", "AFC Bournemouth": "Premier League",
    "Wolverhampton Wanderers": "Premier League", "Sunderland": "Premier League",
    "Leeds United": "Premier League", "Burnley": "Premier League",
    # La Liga
    "Real Madrid": "La Liga", "FC Barcelona": "La Liga", "Atletico de Madrid": "La Liga",
    "Real Sociedad": "La Liga", "Athletic Bilbao": "La Liga", "Real Betis Balompie": "La Liga",
    "Villarreal": "La Liga", "Sevilla": "La Liga", "Valencia": "La Liga",
    "RCD Espanyol": "La Liga", "Celta de Vigo": "La Liga", "Rayo Vallecano": "La Liga",
    "CA Osasuna": "La Liga", "Girona": "La Liga", "Getafe": "La Liga",
    # Bundesliga
    "Bayern Munich": "Bundesliga", "Borussia Dortmund": "Bundesliga", "RB Leipzig": "Bundesliga",
    "Bayer 04 Leverkusen": "Bundesliga", "Eintracht Frankfurt": "Bundesliga", "VfL Wolfsburg": "Bundesliga",
    "Borussia Monchengladbach": "Bundesliga", "1.FSV Mainz 05": "Bundesliga", "SC Freiburg": "Bundesliga",
    "1.FC Union Berlin": "Bundesliga", "TSG 1899 Hoffenheim": "Bundesliga", "VfB Stuttgart": "Bundesliga",
    "FC Augsburg": "Bundesliga", "SV Werder Bremen": "Bundesliga", "1.FC Koln": "Bundesliga",
    "FC St. Pauli": "Bundesliga", "1.FC Heidenheim 1846": "Bundesliga",
    # Serie A
    "Juventus": "Serie A", "Inter Milan": "Serie A", "AC Milan": "Serie A", "SSC Napoli": "Serie A",
    "Atalanta BC": "Serie A", "AS Roma": "Serie A", "Lazio": "Serie A", "Fiorentina": "Serie A",
    "Torino": "Serie A", "Bologna 1909": "Serie A", "Udinese Calcio": "Serie A",
    "Genoa CFC": "Serie A", "US Lecce": "Serie A", "Hellas Verona": "Serie A", "Como 1907": "Serie A",
    # Ligue 1
    "Paris Saint-Germain": "Ligue 1", "Olympique Marseille": "Ligue 1", "Olympique Lyon": "Ligue 1",
    "AS Monaco": "Ligue 1", "LOSC Lille": "Ligue 1", "Stade Rennais": "Ligue 1",
    "OGC Nice": "Ligue 1", "RC Lens": "Ligue 1", "FC Lorient": "Ligue 1",
    "Stade de Reims": "Ligue 1", "FC Nantes": "Ligue 1", "Stade Brestois 29": "Ligue 1",
    "Toulouse": "Ligue 1", "RC Strasbourg Alsace": "Ligue 1", "AJ Auxerre": "Ligue 1",
    # Eredivisie
    "Ajax Amsterdam": "Eredivisie", "PSV Eindhoven": "Eredivisie", "Feyenoord Rotterdam": "Eredivisie",
    "AZ Alkmaar": "Eredivisie", "FC Twente": "Eredivisie", "FC Utrecht": "Eredivisie",
    "FC Volendam": "Eredivisie",
    # Primeira Liga
    "SL Benfica": "Primeira Liga", "FC Porto": "Primeira Liga", "Sporting CP": "Primeira Liga",
    "SC Braga": "Primeira Liga", "Vitoria Guimaraes SC": "Primeira Liga",
    # Belgium
    "Club Brugge KV": "Belgian Pro League", "KRC Genk": "Belgian Pro League", "RSC Anderlecht": "Belgian Pro League",
    "Royal Antwerp": "Belgian Pro League", "KAA Gent": "Belgian Pro League", "Standard Liege": "Belgian Pro League",
    "Union Saint-Gilloise": "Belgian Pro League", "SK Beveren": "Belgian Pro League",
    # Scotland
    "Celtic": "Scottish Premiership", "Rangers": "Scottish Premiership",
    # Turkey
    "Galatasaray": "Super Lig", "Fenerbahce": "Super Lig", "Besiktas JK": "Super Lig",
    "Trabzonspor": "Super Lig", "Basaksehir FK": "Super Lig", "Samsunspor": "Super Lig",
    # Austria / Switzerland
    "Red Bull Salzburg": "Austrian Bundesliga", "SK Sturm Graz": "Austrian Bundesliga",
    "SK Rapid Wien": "Austrian Bundesliga", "Austria Wien": "Austrian Bundesliga",
    "BSC Young Boys": "Swiss Super League", "FC Basel 1893": "Swiss Super League",
    "Servette FC": "Swiss Super League", "FC Zurich": "Swiss Super League",
    # Czech / Croatia / Serbia / Ukraine
    "SK Slavia Prague": "Czech First League", "AC Sparta Prague": "Czech First League",
    "Viktoria Plzen": "Czech First League",
    "GNK Dinamo Zagreb": "Croatian First League", "HNK Hajduk Split": "Croatian First League",
    "Red Star Belgrade": "Serbian SuperLiga", "FK Partizan Belgrade": "Serbian SuperLiga",
    "Shakhtar Donetsk": "Ukrainian Premier League", "Dynamo Kyiv": "Ukrainian Premier League",
    # MLS / Liga MX
    "Los Angeles FC": "MLS", "LA Galaxy": "MLS", "Inter Miami CF": "MLS",
    "Seattle Sounders FC": "MLS", "Atlanta United FC": "MLS", "New York City FC": "MLS",
    "Toronto FC": "MLS", "Vancouver Whitecaps FC": "MLS", "CF Montreal": "MLS",
    "Club America": "Liga MX", "CF Monterrey": "Liga MX", "Tigres UANL": "Liga MX",
    "Guadalajara": "Liga MX", "Cruz Azul": "Liga MX", "Pachuca": "Liga MX",
    # Brazil / Argentina
    "Sociedade Esportiva Palmeiras": "Brazilian Serie A", "CR Flamengo": "Brazilian Serie A",
    "Sao Paulo FC": "Brazilian Serie A", "Santos FC": "Brazilian Serie A",
    "SC Corinthians Paulista": "Brazilian Serie A", "Botafogo": "Brazilian Serie A",
    "Fluminense FC": "Brazilian Serie A",
    "CA River Plate": "Argentine Primera Division", "CA Boca Juniors": "Argentine Primera Division",
    "Racing Club": "Argentine Primera Division",
    # Asia
    "Kawasaki Frontale": "J1 League", "Yokohama F. Marinos": "J1 League",
    "Urawa Red Diamonds": "J1 League", "Nagoya Grampus": "J1 League",
    "Jeonbuk Hyundai Motors": "K League 1", "Ulsan HD": "K League 1", "FC Seoul": "K League 1",
    "Al-Hilal SFC": "Saudi Pro League", "Al-Nassr FC": "Saudi Pro League",
    "Al-Ittihad Club": "Saudi Pro League", "Al-Ahli SFC": "Saudi Pro League",
    "Al-Qadsiah FC": "Saudi Pro League", "Al-Ettifaq": "Saudi Pro League",
    "Al-Duhail SC": "Qatar Stars League", "Al-Sadd SC": "Qatar Stars League",
    "Al-Rayyan SC": "Qatar Stars League", "Al-Gharafa SC": "Qatar Stars League",
    "Al-Ain FC": "UAE Pro League", "Shabab Al-Ahli Club": "UAE Pro League",
    # Africa
    "Al Ahly FC": "Egyptian Premier League", "Zamalek SC": "Egyptian Premier League",
    "Pyramids FC": "Egyptian Premier League",
    "Mamelodi Sundowns FC": "South African Premier Division",
    "Orlando Pirates": "South African Premier Division",
    "Kaizer Chiefs": "South African Premier Division",
}


def _normalize(text):
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    # drop common club-type tokens so variants collapse together
    text = re.sub(r"\b(fc|cf|sc|afc|ac|cd|club|calcio|1909|1907)\b", " ", text)
    text = re.sub(r"[^a-z0-9& ]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


_NORM_CLUB_TO_LEAGUE = {_normalize(k): v for k, v in CLUB_TO_LEAGUE.items()}


def league_for_club(club):
    if not club:
        return None
    return _NORM_CLUB_TO_LEAGUE.get(_normalize(club))


def league_strength_for_club(club):
    league = league_for_club(club)
    if league is None:
        return DEFAULT_STRENGTH
    return LEAGUE_STRENGTH.get(league, DEFAULT_STRENGTH)
