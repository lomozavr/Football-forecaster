import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

TEAMS_TO_ADD = {
    "Czech Republic": [
        ("Jindřich Staněk", "GK", 28, 7.2), ("Matěj Kovář", "GK", 24, 7.5), ("Vítězslav Jaroš", "GK", 23, 7.0),
        ("Tomáš Holeš", "DF", 31, 7.3), ("Jakub Brabec", "DF", 32, 7.0), ("David Zima", "DF", 23, 7.5),
        ("Ladislav Krejčí", "DF", 25, 7.5), ("Vladimír Coufal", "DF", 31, 7.8), ("Jaroslav Zelený", "DF", 32, 7.0),
        ("Martin Vitík", "DF", 21, 7.0), ("David Jurásek", "DF", 24, 7.3),
        ("Tomáš Souček", "MF", 29, 8.3), ("Michal Sadílek", "MF", 25, 7.5), ("Antonín Barák", "MF", 29, 7.5),
        ("Lukáš Provod", "MF", 27, 7.5), ("Ondřej Lingr", "MF", 25, 7.3), ("Pavel Šulc", "MF", 23, 7.5),
        ("Alex Král", "MF", 26, 7.2),
        ("Patrik Schick", "FW", 28, 8.5), ("Adam Hložek", "FW", 22, 7.8), ("Mojmír Chytil", "FW", 25, 7.3),
        ("Tomáš Čvančara", "FW", 24, 7.5), ("Jan Kuchta", "FW", 27, 7.3), ("Václav Černý", "FW", 26, 7.5),
        ("Vasil Kušej", "FW", 24, 7.0),
    ],
    "Norway": [
        ("Ørjan Nyland", "GK", 35, 7.2), ("Mathias Dyngeland", "GK", 28, 7.0), ("Egil Selvik", "GK", 27, 6.5),
        ("Andreas Hanche-Olsen", "DF", 27, 7.2), ("Leo Østigård", "DF", 24, 7.5), ("Julian Ryerson", "DF", 26, 7.8),
        ("Birger Meling", "DF", 29, 7.2), ("Marcus Pedersen", "DF", 24, 7.3), ("Kristoffer Ajer", "DF", 26, 7.5),
        ("Stian Gregersen", "DF", 29, 7.0), ("Fredrik Bjørkan", "DF", 26, 7.0),
        ("Martin Ødegaard", "MF", 25, 9.0), ("Sander Berge", "MF", 26, 7.8), ("Mats Møller Dæhli", "MF", 29, 7.3),
        ("Kristian Thorstvedt", "MF", 25, 7.5), ("Hugo Vetlesen", "MF", 24, 7.3), ("Patrick Berg", "MF", 26, 7.2),
        ("Oscar Bobb", "MF", 21, 7.5),
        ("Erling Haaland", "FW", 24, 9.5), ("Alexander Sørloth", "FW", 28, 8.2), ("Jørgen Strand Larsen", "FW", 24, 7.5),
        ("Antonio Nusa", "FW", 19, 7.5), ("Ola Solbakken", "FW", 25, 7.2), ("Erik Botheim", "FW", 24, 7.3),
        ("Bård Finne", "FW", 29, 7.0),
    ],
    "Bosnia and Herzegovina": [
        ("Ibrahim Šehić", "GK", 35, 7.2), ("Nikola Vasilj", "GK", 28, 7.3), ("Kenan Pirić", "GK", 29, 6.8),
        ("Sead Kolašinac", "DF", 31, 7.8), ("Dennis Hadžikadunić", "DF", 26, 7.3), ("Jusuf Gazibegović", "DF", 24, 7.2),
        ("Adnan Kovačević", "DF", 29, 7.0), ("Siniša Saničanin", "DF", 29, 6.8), ("Nihad Mujakić", "DF", 26, 7.0),
        ("Amar Dedić", "DF", 23, 7.5), ("Tarik Muharemović", "DF", 21, 6.8),
        ("Miralem Pjanić", "MF", 34, 8.0), ("Rade Krunić", "MF", 30, 7.5), ("Gojko Cimirot", "MF", 31, 7.2),
        ("Amir Hadžiahmetović", "MF", 27, 7.3), ("Ivan Bašić", "MF", 22, 7.0), ("Benjamin Tahirović", "MF", 21, 7.3),
        ("Amar Rahmanović", "MF", 30, 7.0),
        ("Edin Džeko", "FW", 38, 8.0), ("Ermedin Demirović", "FW", 26, 7.8), ("Luka Menalo", "FW", 28, 7.2),
        ("Smail Prevljak", "FW", 29, 7.0), ("Haris Tabaković", "FW", 30, 7.3), ("Nemanja Bilbija", "FW", 33, 7.0),
        ("Dal Varešanović", "FW", 22, 7.0),
    ],
    "Curacao": [
        ("Eloy Room", "GK", 35, 7.0), ("Tyrick Bodak", "GK", 22, 6.5), ("Trevor Doornbusch", "GK", 25, 6.5),
        ("Cuco Martina", "DF", 36, 7.0), ("Jurien Gaari", "DF", 30, 7.0), ("Shanon Carmelia", "DF", 29, 6.8),
        ("Nathangelo Markelo", "DF", 25, 6.8), ("Roshon van Eijma", "DF", 26, 7.0), ("Justin Ogenia", "DF", 25, 6.8),
        ("Dylan Timber", "DF", 22, 6.8), ("Shurandy Sambo", "DF", 23, 7.0),
        ("Leandro Bacuna", "MF", 33, 7.5), ("Jarchinio Antonia", "MF", 33, 7.2), ("Kenji Gorré", "MF", 31, 7.3),
        ("Juninho Bacuna", "MF", 27, 7.5), ("Godfried Roemeratoe", "MF", 24, 7.0), ("Vurnon Anita", "MF", 37, 7.0),
        ("Roly Bonevacia", "MF", 32, 7.2),
        ("Rangelo Janga", "FW", 32, 7.5), ("Anthony van den Hurk", "FW", 31, 7.2), ("Charlison Benschop", "FW", 35, 7.0),
        ("Jeremy Antonisse", "FW", 22, 6.8), ("Richairo Zivkovic", "FW", 27, 7.0), ("Gervane Kastaneer", "FW", 28, 7.2),
        ("Aron van der Laken", "FW", 21, 6.8),
    ],
    "Haiti": [
        ("Alexandre Pierre", "GK", 23, 6.8), ("Josué Duverger", "GK", 24, 6.5), ("Isaac Rouaud", "GK", 26, 6.3),
        ("Ricardo Adé", "DF", 34, 7.2), ("Dulysse François", "DF", 26, 6.8), ("Mechack Jérôme", "DF", 34, 7.0),
        ("Steeven Saba", "DF", 30, 7.0), ("Carlens Arcus", "DF", 28, 7.0), ("Jean-Kévin Duverne", "DF", 27, 7.2),
        ("Wilde-Donald Guerrier", "DF", 35, 6.8), ("Alex Junior", "DF", 23, 6.8),
        ("Bryan Alceus", "MF", 28, 7.0), ("Carl Fred Sainté", "MF", 23, 7.0), ("Leverton Pierre", "MF", 26, 7.2),
        ("Dany Jean", "MF", 23, 7.0), ("Fafa Picault", "MF", 33, 7.3), ("Derrick Etienne", "MF", 27, 7.3),
        ("Louicius Don Deedson", "MF", 23, 6.8),
        ("Frantzdy Pierrot", "FW", 29, 7.5), ("Duckens Nazon", "FW", 30, 7.5), ("Mondy Prunier", "FW", 24, 7.0),
        ("Carnejy Antoine", "FW", 33, 7.0), ("Jonel Désiré", "FW", 27, 7.0), ("Bicou Bissainthe", "FW", 25, 6.8),
        ("Judy Durand", "FW", 23, 6.8),
    ],
    "DR Congo": [
        ("Lionel Mpasi", "GK", 30, 7.2), ("Dimitry Bertaud", "GK", 26, 7.0), ("Baggio Siadi", "GK", 27, 6.5),
        ("Chancel Mbemba", "DF", 31, 8.0), ("Arthur Masuaku", "DF", 30, 7.5), ("Gédéon Kalulu", "DF", 27, 7.2),
        ("Joris Kayembe", "DF", 30, 7.0), ("Dylan Batubinsika", "DF", 28, 7.2), ("Brian Bayeye", "DF", 24, 7.0),
        ("Henock Inonga", "DF", 31, 7.0), ("Rocky Bushiri", "DF", 25, 6.8),
        ("Gaël Kakuta", "MF", 33, 7.5), ("Samuel Moutoussamy", "MF", 28, 7.3), ("Charles Pickel", "MF", 27, 7.2),
        ("Edo Kayembe", "MF", 26, 7.3), ("Théo Bongonda", "MF", 29, 7.5), ("Grady Diangana", "MF", 26, 7.2),
        ("Silas Katompa", "MF", 25, 7.5),
        ("Cédric Bakambu", "FW", 33, 7.8), ("Yoane Wissa", "FW", 28, 8.0), ("Fiston Mayele", "FW", 30, 7.3),
        ("Simon Banza", "FW", 28, 7.5), ("Jackson Muleka", "FW", 25, 7.3), ("Meschack Elia", "FW", 27, 7.5),
        ("Noah Sadiki", "FW", 21, 7.0),
    ],
    "Cape Verde": [
        ("Vozinha", "GK", 37, 7.0), ("Márcio Rosa", "GK", 27, 6.5), ("Tiago", "GK", 25, 6.3),
        ("Stopira", "DF", 36, 7.0), ("Roberto Lopes", "DF", 32, 7.2), ("Pico", "DF", 32, 6.8),
        ("Dylan Tavares", "DF", 29, 7.0), ("Steven Moreira", "DF", 30, 7.2), ("Logan Costa", "DF", 23, 7.3),
        ("Wagner", "DF", 27, 6.8), ("Edilson", "DF", 25, 6.8),
        ("Jamiro Monteiro", "MF", 30, 7.5), ("Kenny Rocha", "MF", 24, 7.0), ("Deroy Duarte", "MF", 25, 7.2),
        ("Patrick Andrade", "MF", 31, 7.0), ("Laros Duarte", "MF", 27, 6.8), ("David Tavares", "MF", 25, 7.0),
        ("Bebé", "MF", 34, 7.0),
        ("Ryan Mendes", "FW", 34, 7.5), ("Garry Rodrigues", "FW", 33, 7.3), ("Jovane Cabral", "FW", 26, 7.5),
        ("Bryan Teixeira", "FW", 23, 7.0), ("Dailon Livramento", "FW", 23, 7.0), ("Fábio", "FW", 27, 6.8),
        ("Hélio Varela", "FW", 22, 6.8),
    ],
    "Jordan": [
        ("Yazid Abu Layla", "GK", 31, 7.0), ("Abdallah Al-Fakhouri", "GK", 24, 6.8), ("Ahmad Nawas", "GK", 28, 6.3),
        ("Yazan Al-Arab", "DF", 29, 7.2), ("Bara' Marei", "DF", 30, 7.0), ("Abdallah Nasib", "DF", 30, 7.2),
        ("Ehsan Haddad", "DF", 30, 7.0), ("Mohammad Abu Hasheesh", "DF", 29, 6.8), ("Salem Al-Ajalin", "DF", 36, 6.8),
        ("Rajaei Ayed", "DF", 31, 6.8), ("Hadi Al-Hourani", "DF", 24, 6.8),
        ("Noor Al-Rawabdeh", "MF", 27, 7.2), ("Nizar Al-Rashdan", "MF", 25, 7.0), ("Ibrahim Sadeh", "MF", 24, 7.0),
        ("Mahmoud Al-Mardi", "MF", 30, 7.2), ("Mousa Al-Taamari", "MF", 27, 8.0), ("Ali Olwan", "MF", 24, 7.2),
        ("Mohammad Abu Zrayq", "MF", 26, 7.0),
        ("Yazan Al-Naimat", "FW", 25, 7.5), ("Hamza Al-Dardour", "FW", 33, 7.0), ("Anas Al-Awadat", "FW", 26, 6.8),
        ("Reziq Bani Hani", "FW", 22, 6.8), ("Mohammad Al-Kloub", "FW", 24, 6.8), ("Ali Iyad", "FW", 23, 6.8),
        ("Mohannad Abu Taha", "FW", 21, 6.8),
    ],
}

def force_add():
    """Принудительно добавляет команды, даже если они уже есть"""
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    total_added = 0
    
    for team, players in TEAMS_TO_ADD.items():
        # Проверяем, есть ли уже игроки этой команды
        cursor.execute("SELECT COUNT(*) FROM player_profiles WHERE team_name = ?", (team,))
        existing_count = cursor.fetchone()[0]
        
        if existing_count > 0:
            print(f"⚠️ {team}: уже есть {existing_count} игроков, удаляем старых...")
            cursor.execute("DELETE FROM player_profiles WHERE team_name = ?", (team,))
        
        print(f"📊 {team}: добавляем {len(players)} игроков...", end=" ")
        
        for name, pos, age, rating in players:
            if pos == 'GK':
                att_util = rating * 5
                def_util = rating * 12
            elif pos == 'DF':
                att_util = rating * 7
                def_util = rating * 11
            elif pos == 'MF':
                att_util = rating * 9
                def_util = rating * 9
            else:
                att_util = rating * 11
                def_util = rating * 7
            
            match_util = (att_util + def_util) / 2
            
            cursor.execute("""
                INSERT INTO player_profiles 
                (team_name, player_name, position, age, rating, attack_utility, defense_utility, match_utility)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (team, name, pos, age, rating, att_util, def_util, match_util))
        
        print("✅")
        total_added += len(players)
    
    # Пересчет силы всех команд
    print("\n🔄 Пересчет силы всех команд...")
    
    cursor.execute("DELETE FROM team_profiles")
    
    cursor.execute("SELECT DISTINCT team_name FROM player_profiles")
    all_teams = [row[0] for row in cursor.fetchall()]
    
    for team in all_teams:
        cursor.execute("""
            SELECT attack_utility, defense_utility, match_utility 
            FROM player_profiles 
            WHERE team_name = ?
            ORDER BY rating DESC
        """, (team,))
        
        utils = cursor.fetchall()
        if utils:
            top = min(11, len(utils))
            att_avg = sum(u[0] for u in utils[:top]) / top
            def_avg = sum(u[1] for u in utils[:top]) / top
            form_avg = sum(u[2] for u in utils[:top]) / top
            
            cursor.execute("""
                INSERT INTO team_profiles (team_name, attack_strength, defense_strength, form_strength)
                VALUES (?, ?, ?, ?)
            """, (team, att_avg, def_avg, form_avg))
    
    conn.commit()
    
    # Статистика
    cursor.execute("SELECT COUNT(*) FROM player_profiles")
    total_players = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(DISTINCT team_name) FROM player_profiles")
    total_teams = cursor.fetchone()[0]
    
    conn.close()
    
    print(f"\n{'='*60}")
    print(f"  ✅ ГОТОВО!")
    print(f"  📊 Добавлено игроков: {total_added}")
    print(f"  👥 Всего игроков: {total_players}")
    print(f"  🏆 Всего сборных: {total_teams}")
    print(f"{'='*60}")

if __name__ == "__main__":
    force_add()