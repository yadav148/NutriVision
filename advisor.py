def generate_advice(nutrition, score):
    messages = []

    if nutrition["Sugar"] > 10:
        messages.append("⚠️ High sugar: May cause fat gain and energy crash.")

    if nutrition["Fat"] > 15:
        messages.append("❌ High fat: Not good for heart and weight control.")

    if nutrition["Sodium"] > 400:
        messages.append("❌ High sodium: Can increase blood pressure.")

    if nutrition["Protein"] >= 10:
        messages.append("✅ Good protein: Helps muscle recovery and growth.")
    else:
        messages.append("⚠️ Low protein: Not ideal for gym and muscle building.")

    if nutrition["Fiber"] < 3:
        messages.append("⚠️ Low fiber: Not good for digestion.")

    if score >= 80:
        verdict = "🟢 Overall: This is a healthy choice."
    elif score >= 60:
        verdict = "🟡 Overall: Okay occasionally, not for daily use."
    else:
        verdict = "🔴 Overall: Better to avoid this product."

    return verdict, messages
