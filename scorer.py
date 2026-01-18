def health_score(nutrition):
    score = 100

    if nutrition["Sugar"] > 10: score -= 20
    if nutrition["Fat"] > 15: score -= 20
    if nutrition["Sodium"] > 400: score -= 20
    if nutrition["Protein"] < 5: score -= 15
    if nutrition["Fiber"] < 3: score -= 10

    return max(score, 0)
def calculate_health_score(nutrition):
    score = 100

    if nutrition["Sugar"] > 10:
        score -= 20

    if nutrition["Fat"] > 15:
        score -= 20

    if nutrition["Sodium"] > 400:
        score -= 20

    if nutrition["Protein"] < 5:
        score -= 15

    if nutrition["Fiber"] < 3:
        score -= 10

    if score < 0:
        score = 0

    return score
