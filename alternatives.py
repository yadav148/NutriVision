def suggest_alternative(nutrition):
    if nutrition["Sugar"] > 10 or nutrition["Fat"] > 15:
        return "🥗 Suggested alternative: Roasted chana, makhana, peanuts, or oats biscuits."
    else:
        return "✅ This is already a decent choice. You can also try fruits or nuts."
