import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

# Обновлённые коэффициенты лиг (на основе предпочтений и официальных рейтингов)
LEAGUE_STRENGTH = {
    # Европа
    "Premier League": 1.0,
    "La Liga": 0.95,
    "Ligue 1": 0.9,
    "Bundesliga": 0.9,
    "Serie A": 0.85,
    "Eredivisie": 0.8,
    "Russian Premier League": 0.8,
    "Primeira Liga": 0.8,
    "Belgian Pro League": 0.75,
    "Scottish Premiership": 0.75,
    "Süper Lig": 0.75,
    "Austrian Bundesliga": 0.7,
    "Swiss Super League": 0.7,
    "Greek Super League": 0.7,
    "Czech First League": 0.7,
    "Croatian First League": 0.65,
    "Serbian SuperLiga": 0.65,
    "Ukrainian Premier League": 0.65,
    "Cypriot First Division": 0.6,

    # Северная и Южная Америка
    "MLS": 0.75,
    "Liga MX": 0.75,
    "Brazilian Série A": 0.8,
    "Argentine Primera División": 0.8,

    # Азия
    "J1 League": 0.7,
    "K League 1": 0.7,
    "Saudi Pro League": 0.75,
    "Qatar Stars League": 0.7,
    "UAE Pro League": 0.65,

    # Африка
    "Egyptian Premier League": 0.7,
    "South African Premier Division": 0.6,
}

# Сопоставление клуба -> лига (не изменялось)
CLUB_TO_LEAGUE = {
    "Manchester City": "Premier League", "Arsenal": "Premier League", "Liverpool": "Premier League",
    "Chelsea": "Premier League", "Manchester United": "Premier League", "Tottenham Hotspur": "Premier League",
    "Newcastle United": "Premier League", "Aston Villa": "Premier League", "Brighton & Hove Albion": "Premier League",
    "West Ham United": "Premier League", "Crystal Palace": "Premier League", "Everton": "Premier League",
    "Fulham": "Premier League", "Brentford": "Premier League", "Nottingham Forest": "Premier League",
    "Leicester City": "Premier League", "Leeds United": "Premier League", "Southampton": "Premier League",
    "Wolverhampton Wanderers": "Premier League",

    "Real Madrid": "La Liga", "FC Barcelona": "La Liga", "Atlético Madrid": "La Liga",
    "Real Sociedad": "La Liga", "Athletic Bilbao": "La Liga", "Real Betis": "La Liga",
    "Villarreal CF": "La Liga", "Sevilla FC": "La Liga", "Valencia CF": "La Liga",
    "RCD Espanyol": "La Liga", "Celta Vigo": "La Liga", "Rayo Vallecano": "La Liga",
    "CA Osasuna": "La Liga", "Girona FC": "La Liga", "Getafe CF": "La Liga",

    "FC Bayern Munich": "Bundesliga", "Borussia Dortmund": "Bundesliga", "RB Leipzig": "Bundesliga",
    "Bayer 04 Leverkusen": "Bundesliga", "Eintracht Frankfurt": "Bundesliga", "VfL Wolfsburg": "Bundesliga",
    "Borussia Mönchengladbach": "Bundesliga", "1. FSV Mainz 05": "Bundesliga", "SC Freiburg": "Bundesliga",
    "1. FC Union Berlin": "Bundesliga", "TSG 1899 Hoffenheim": "Bundesliga", "VfB Stuttgart": "Bundesliga",
    "FC Augsburg": "Bundesliga", "SV Werder Bremen": "Bundesliga",

    "Juventus FC": "Serie A", "Inter Milan": "Serie A", "AC Milan": "Serie A", "SSC Napoli": "Serie A",
    "Atalanta BC": "Serie A", "AS Roma": "Serie A", "Lazio": "Serie A", "Fiorentina": "Serie A",
    "Torino FC": "Serie A", "Bologna FC 1909": "Serie A", "Udinese Calcio": "Serie A",
    "Genoa CFC": "Serie A", "US Lecce": "Serie A", "Hellas Verona": "Serie A",
    "AC Monza": "Serie A", "US Sassuolo": "Serie A", "Empoli FC": "Serie A",

    "Paris Saint-Germain": "Ligue 1", "Olympique Marseille": "Ligue 1", "Olympique Lyon": "Ligue 1",
    "AS Monaco": "Ligue 1", "LOSC Lille": "Ligue 1", "Stade Rennais FC": "Ligue 1",
    "OGC Nice": "Ligue 1", "RC Lens": "Ligue 1", "FC Lorient": "Ligue 1",
    "Stade de Reims": "Ligue 1", "Montpellier HSC": "Ligue 1", "FC Nantes": "Ligue 1",
    "Toulouse FC": "Ligue 1", "Clermont Foot": "Ligue 1", "AJ Auxerre": "Ligue 1",

    "Ajax Amsterdam": "Eredivisie", "PSV Eindhoven": "Eredivisie", "Feyenoord": "Eredivisie",
    "AZ Alkmaar": "Eredivisie", "FC Twente": "Eredivisie", "FC Utrecht": "Eredivisie",

    "SL Benfica": "Primeira Liga", "FC Porto": "Primeira Liga", "Sporting CP": "Primeira Liga",
    "SC Braga": "Primeira Liga",

    "Club Brugge KV": "Belgian Pro League", "KRC Genk": "Belgian Pro League", "RSC Anderlecht": "Belgian Pro League",
    "Royal Antwerp FC": "Belgian Pro League", "KAA Gent": "Belgian Pro League", "Standard Liège": "Belgian Pro League",

    "Celtic FC": "Scottish Premiership", "Rangers FC": "Scottish Premiership",

    "Galatasaray": "Süper Lig", "Fenerbahce": "Süper Lig", "Besiktas JK": "Süper Lig",
    "Trabzonspor": "Süper Lig",

    "Red Bull Salzburg": "Austrian Bundesliga", "SK Sturm Graz": "Austrian Bundesliga",

    "BSC Young Boys": "Swiss Super League", "FC Basel 1893": "Swiss Super League",

    "Zenit St. Petersburg": "Russian Premier League", "CSKA Moscow": "Russian Premier League",
    "Spartak Moscow": "Russian Premier League", "Lokomotiv Moscow": "Russian Premier League",

    "Shakhtar Donetsk": "Ukrainian Premier League", "Dynamo Kyiv": "Ukrainian Premier League",

    "Los Angeles FC": "MLS", "LA Galaxy": "MLS", "Inter Miami CF": "MLS",
    "Seattle Sounders FC": "MLS", "Atlanta United": "MLS", "New York City FC": "MLS",
    "Toronto FC": "MLS", "Vancouver Whitecaps FC": "MLS", "CF Montréal": "MLS",

    "Club América": "Liga MX", "CF Monterrey": "Liga MX", "Tigres UANL": "Liga MX",
    "CD Guadalajara": "Liga MX", "Cruz Azul": "Liga MX", "Pachuca": "Liga MX",

    "SE Palmeiras": "Brazilian Série A", "CR Flamengo": "Brazilian Série A",
    "São Paulo FC": "Brazilian Série A", "Santos FC": "Brazilian Série A",
    "SC Corinthians": "Brazilian Série A", "Grêmio FBPA": "Brazilian Série A",

    "River Plate": "Argentine Primera División", "Boca Juniors": "Argentine Primera División",
    "Racing Club": "Argentine Primera División",

    "Kawasaki Frontale": "J1 League", "Yokohama F. Marinos": "J1 League",
    "Urawa Red Diamonds": "J1 League", "Nagoya Grampus": "J1 League",

    "Jeonbuk Hyundai Motors": "K League 1", "Ulsan Hyundai": "K League 1",
    "FC Seoul": "K League 1",

    "Al-Hilal SFC": "Saudi Pro League", "Al-Nassr FC": "Saudi Pro League",
    "Al-Ittihad Club": "Saudi Pro League", "Al-Ahli SFC": "Saudi Pro League",

    "Al-Duhail SC": "Qatar Stars League", "Al-Sadd SC": "Qatar Stars League",

    "Al-Ain FC": "UAE Pro League", "Shabab Al-Ahli Club": "UAE Pro League",

    "Al Ahly SC": "Egyptian Premier League", "Zamalek SC": "Egyptian Premier League",

    "Mamelodi Sundowns FC": "South African Premier Division",
    "Orlando Pirates": "South African Premier Division",
    "Kaizer Chiefs": "South African Premier Division",
}

def assign_strength():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # Добавляем league_strength, если нет
    cur.execute("PRAGMA table_info(player_profiles)")
    cols = [c[1] for c in cur.fetchall()]
    if 'league_strength' not in cols:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN league_strength REAL DEFAULT 0.7")
    conn.commit()

    cur.execute("SELECT player_name, team_name, club FROM player_profiles WHERE club IS NOT NULL AND club != ''")
    rows = cur.fetchall()
    updated = 0
    for name, team, club in rows:
        league = CLUB_TO_LEAGUE.get(club)
        if league:
            strength = LEAGUE_STRENGTH.get(league, 0.7)
        else:
            strength = 0.7
        cur.execute("UPDATE player_profiles SET league_strength = ? WHERE team_name = ? AND player_name = ?",
                    (strength, team, name))
        updated += 1
    conn.commit()
    conn.close()
    print(f"✅ Назначены коэффициенты лиг для {updated} игроков.")

if __name__ == "__main__":
    assign_strength()