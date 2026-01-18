def gym_advice(nutrition):
    if nutrition["Protein"] > 10 and nutrition["Sugar"] < 5:
        return "✅ Good for gym"
    else:
        return "❌ Not good for gym"
