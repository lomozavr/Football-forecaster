"""
Скрипт предварительной загрузки данных всех сборных ЧМ-2026.
Собирает составы, рейтинги и форму через FotMob API и сохраняет в кэш БД.
Первый запуск займет 10-20 минут, зато потом прогнозы будут мгновенными.
"""
import os
import sys
import time
import yaml

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

from DATA_COLLECTOR.api_service import football_data_service

def main():
    config_path = os.path.join(PROJECT_ROOT, "DATA", "config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    
    teams = config["tournaments"]["World_Cup_2026"]["teams"]
    total = len(teams)
    
    print(f"🌍 Начинаем загрузку данных {total} сборных ЧМ-2026...")
    print(f"   Это займет 10-20 минут. Не закрывайте окно!\n")
    
    service = football_data_service()
    success = 0
    failed = []
    
    for i, team in enumerate(teams, 1):
        print(f"[{i}/{total}] Загружаем: {team}...", end=" ", flush=True)
        try:
            snapshot = service.build_team_snapshot(team, force_refresh=True)
            print(f"✅ OK (сила: {snapshot.overall_strength:.1f}, "
                  f"атака: {snapshot.attack_strength:.1f}, "
                  f"защита: {snapshot.defense_strength:.1f}, "
                  f"форма: {snapshot.form_strength:.1f}, "
                  f"игроков: {len(snapshot.players)})")
            success += 1
        except Exception as e:
            print(f"❌ ОШИБКА: {e}")
            failed.append(team)
        
        # Пауза 2 секунды между запросами, чтобы FotMob не заблокировал
        if i < total:
            time.sleep(2)
    
    print("\n" + "="*60)
    print(f"✅ Успешно загружено: {success}/{total}")
    if failed:
        print(f"❌ Не удалось загрузить: {', '.join(failed)}")
        print("   Эти команды можно будет загрузить вручную через веб-интерфейс.")
    print("="*60)
    print("\nТеперь перезапустите сервер (python WEB\\app.py) — прогнозы будут мгновенными!")

if __name__ == "__main__":
    main()