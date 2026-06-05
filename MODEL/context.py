def calculate_context_modifier(team_is_home, is_knockout_stage, config):
    modifier = 1.0
    
    if team_is_home:
        modifier += config['context_factors']['home_advantage']
        
    if is_knockout_stage:
        # В плей-офф слабые команды играют лучше ожидаемого (кураж), 
        # а фавориты могут ошибаться (давление). Добавляем случайный шум.
        import random
        pressure_noise = random.uniform(-0.1, 0.15) 
        modifier *= (config['context_factors']['knockout_pressure_multiplier'] + pressure_noise)
        
    return modifier