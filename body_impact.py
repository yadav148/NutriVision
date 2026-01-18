def analyze_body_impact(nutrition):
    impact = {
        "Heart": "✅ Good",
        "Brain": "✅ Good",
        "Muscles": "✅ Good",
        "Digestion": "✅ Good",
        "Weight/Fat": "✅ Good"
    }

    # Rules
    if nutrition["Sodium"] > 400 or nutrition["Fat"] > 15:
        impact["Heart"] = "❌ Bad for heart"

    if nutrition["Sugar"] > 10:
        impact["Brain"] = "⚠️ Sugar spike risk"

    if nutrition["Protein"] < 5:
        impact["Muscles"] = "❌ Low protein"

    if nutrition["Fiber"] < 3:
        impact["Digestion"] = "⚠️ Low fiber"

    if nutrition["Sugar"] > 10 or nutrition["Fat"] > 15:
        impact["Weight/Fat"] = "❌ Weight gain risk"

    return impact
