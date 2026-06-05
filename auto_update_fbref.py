import soccerdata as sd
import pandas as pd
import sqlite3
import os
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# Список сборных для обновления (можно расширить до всех 48)
# Используем официальные названия FBref
TEAMS_TO_UPDATE = [
    "Argentina", "France", "Brazil", "Germany", "England", 
    "Spain", "Portugal", "Netherlands", "Belgium", "USA"
]

def calculate_rating(row):
    """Превращает статистику FBref в рейтинг 6.0 - 9.0"""
    # Базовый рейтинг
    rating = 6.5
    
    # Бонусы за статистику (нормализованные)
    if pd.notna(row.get('Gls')): rating += row['Gls'] * 0.5       # Голы
    if pd.notna(row.get('Ast')): rating += row['Ast'] * 0.3       # Ассисты
    if pd.notna(row.get('xG')): rating += row['xG'] * 0.4         # Ожидаемые голы
    if pd.notna(row.get('SCA')): rating += row['SCA'] * 0.1       # Создание моментов
    
    # Ограничиваем диапазон 6.0 - 9.5
    return round(max(6.0, min(9.5, rating)), 2)

def update_database():
    print("🚀 Запуск обновления через FBref (soccerdata)...\n")
    
    # Инициализируем модуль FBref для международных матчей
    fbref = sd.FBref(leagues="INT-WC", seasons="2024-2025")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    
    total_players = 0
    
    for team in TEAMS_TO_UPDATE:
        print(f"🔄 Загружаем {team}...", end=" ")
        try:
            # Скачиваем статистику игроков (стандартная + продвинутая)
            stats = fbref.read_player_season_stats(stat_type="standard")
            
            # Фильтруем по нужной стране
            team_stats = stats[stats['Squad'] == team].copy()
            
            if team_stats.empty:
                print("⚠️ Нет данных (возможно, не играли в этом сезоне)")
                continue
            
            players_added = 0
            for _, row in team_stats.iterrows():
                name = row['Player']
                pos = row['Pos'].split(',')[0].strip() # Берем основную позицию
                
                # Нормализация позиции
                if 'GK' in pos: pos_norm = 'GK'
                elif 'DF' in pos: pos_norm = 'DF'
                elif 'MF' in pos: pos_norm = 'MF'
                else: pos_norm = 'FW'
                
                age = int(row['Age'].split('-')[0]) if isinstance(row['Age'], str) else 25
                rating = calculate_rating(row)
                
                # Расчет utility для твоей модели
                att_util = rating * 10 + (row.get('Gls', 0) * 2)
                def_util = rating * 10 
                match_util = (att_util + def_util) / 2
                
                cursor.execute("""
                    INSERT OR REPLACE INTO player_profiles 
                    (team_name, player_name, position, age, appearances, starts, minutes, rating,
                     goals, assists, shots, key_passes, tackles, interceptions, clean_sheets,
                     availability, selection_score, attack_utility, defense_utility, match_utility,
                     source_provider, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    team, name, pos_norm, age, 
                    float(row.get('MP', 0)), float(row.get('Starts', 0)), float(row.get('Min', 0)), rating,
                    float(row.get('Gls', 0)), float(row.get('Ast', 0)), 0.0, 0.0, 0.0, 0.0, 0.0, 
                    1.0, rating*10, att_util, def_util, match_util, 
                    'fbref-soccerdata', now
                ))
                players_added += 1
            
            print(f"✅ Успешно! Добавлено {players_added} игроков.")
            total_players += players_added
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    # Пересчет силы команд (как в твоем исправленном import_csv.py)
    print("\n🔄 Пересчет силы команд...")
    cursor.execute("DELETE FROM team_profiles")
    
    cursor.execute("""
        SELECT team_name, attack_utility, defense_utility, match_utility 
        FROM player_profiles WHERE source_provider = 'fbref-soccerdata'
    """)
    players = cursor.fetchall()
    
    team_stats = {}
    for p in players:
        team, att, def_, form = p
        if team not in team_stats:
            team_stats[team] = {'att': [], 'def': [], 'form': []}
        team_stats[team]['att'].append(att)
        team_stats[team]['def'].append(def_)
        team_stats[team]['form'].append(form)

    for team, stats in team_stats.items():
        sorted_att = sorted(stats['att'], reverse=True)[:11]
        sorted_def = sorted(stats['def'], reverse=True)[:11]
        sorted_form = sorted(stats['form'], reverse=True)[:11]
        
        avg_att = sum(sorted_att) / len(sorted_att)
        avg_def = sorted_def and sum(sorted_def) / len(sorted_def) or 50
        avg_form = sorted_form and sum(sorted_form) / len(sorted_form) or 50
        
        cursor.execute("""
            INSERT OR REPLACE INTO team_profiles 
            (team_name, source_provider, attack_strength, defense_strength, form_strength, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (team, 'fbref-soccerdata', avg_att, avg_def, avg_form, now))

    conn.commit()
    conn.close()
    print(f"\n🎉 ГОТОВО! Всего обновлено игроков: {total_players}")
    print("Перезапусти сервер: python WEB\\app.py")

if __name__ == "__main__":
    update_database()