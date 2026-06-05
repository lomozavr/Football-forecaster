import numpy as np

def calculate_weighted_form(recent_ratings):
    """
    Рассчитывает форму с затуханием: последние матчи важнее.
    recent_ratings: список оценок от новых к старым [8.0, 7.5, 6.0, 7.0, 7.2]
    """
    weights = np.linspace(1.5, 0.5, len(recent_ratings))
    weights = weights / weights.sum()
    return np.dot(recent_ratings, weights)