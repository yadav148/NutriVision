import os
import streamlit as st
from PIL import Image
import pandas as pd
import plotly.express as px
from pdf_report import generate_pdf

from ocr import extract_text
from analyzer import parse_nutrition
from scorer import calculate_health_score
from gym_advisor import gym_advice
from body_impact import analyze_body_impact
from advisor import generate_advice
from alternatives import suggest_alternative

# ================== PAGE CONFIG ==================
st.set_page_config(page_title="NutriVision", layout="wide")

# ================== TITLE ==================
st.markdown("""
<style>
.big-title {
    font-size:42px;
    font-weight:bold;
    color:#2ECC71;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🥗 NutriVision – Smart Food Analyzer</div>', unsafe_allow_html=True)

# ================== SIDEBAR ==================
st.sidebar.title("🥗 NutriVision")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "🥗 Single Product", "🔁 Compare Products", "📷 Image Analyzer"]
)

# ================== HOME PAGE ==================
if page == "🏠 Home":
    st.header("🏠 Welcome to NutriVision")

    st.write("""
    NutriVision is a Smart Food Analyzer that helps you:

    ✅ Understand what's inside your food  
    ✅ Check if it's good for gym, heart, digestion  
    ✅ Get a health score (0–100)  
    ✅ Compare two products  
    ✅ Get healthier alternatives  

    ---
    ### 🧠 How Health Score Works?
    We start from 100 and subtract points if:
    - Sugar is too high  
    - Fat is too high  
    - Sodium is too high  
    - Protein or Fiber is too low  

    ---
    ### 🧍 Body Impact Analysis
    We analyze how food affects:
    ❤️ Heart  
    🧠 Brain  
    💪 Muscles  
    🫃 Digestion  
    ⚖️ Weight/Fat  

    ---
    👈 Choose a feature from the LEFT SIDEBAR
    """)

    st.success("Select a feature from the sidebar to begin!")

# ================== SINGLE PRODUCT PAGE ==================
elif page == "🥗 Single Product":
    st.header("🥗 Single Product Analyzer")

    col1, col2, col3 = st.columns(3)

    with col1:
        protein = st.number_input("Protein (g)", min_value=0, value=5)
        fat = st.number_input("Fat (g)", min_value=0, value=10)

    with col2:
        sugar = st.number_input("Sugar (g)", min_value=0, value=5)
        fiber = st.number_input("Fiber (g)", min_value=0, value=3)

    with col3:
        sodium = st.number_input("Sodium (mg)", min_value=0, value=300)

    nutrition = {
        "Protein": protein,
        "Fat": fat,
        "Sugar": sugar,
        "Sodium": sodium,
        "Fiber": fiber
    }

    # ---------- DASHBOARD ----------
    score = calculate_health_score(nutrition)

    st.subheader("🧮 Health Score")
    st.metric("Score (out of 100)", score)

    # Table
    df = pd.DataFrame(list(nutrition.items()), columns=["Nutrient", "Value"])
    st.subheader("📋 Nutrition Table")
    st.dataframe(df)

    # Charts
    st.subheader("📊 Nutrient Bar Chart")
    fig_bar = px.bar(df, x="Nutrient", y="Value", text="Value")
    st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("🥧 Nutrient Composition")
    fig_pie = px.pie(df, names="Nutrient", values="Value")
    st.plotly_chart(fig_pie, use_container_width=True)

    # Body Impact
    st.subheader("🧍 Body Impact Analysis")
    impact = analyze_body_impact(nutrition)
    for part, status in impact.items():
        st.write(f"**{part}:** {status}")

    # Body Image
    body_path = os.path.join("assets", "body.png")
    if os.path.exists(body_path):
        st.image(body_path, caption="Human Body Map", use_container_width=True)

    # Smart Advice
    verdict, messages = generate_advice(nutrition, score)
    st.subheader("🧠 Smart Health Advice")
    st.write(verdict)
    for msg in messages:
        st.write(msg)

        st.subheader("📄 Download Report")

    if st.button("📥 Generate PDF Report"):
       generate_pdf(
        nutrition,
        score,
        verdict,
        messages,
        filename="NutriVision_Report.pdf"
    )
    st.success("✅ Report generated: NutriVision_Report.pdf (check project folder)")


    # Alternative
    alt = suggest_alternative(nutrition)
    st.subheader("🥗 Healthier Alternative")
    st.info(alt)

# ================== IMAGE ANALYZER PAGE ==================
elif page == "📷 Image Analyzer":
    st.header("📷 Analyze from Food Label Image")

    uploaded_file = st.file_uploader("Upload food label image", type=["jpg","png","jpeg"])

    if uploaded_file:
        img = Image.open(uploaded_file)
        img.save("temp.jpg")

        st.image(img, caption="Uploaded Image", use_container_width=True)

        text = extract_text("temp.jpg")
        st.subheader("📄 Extracted Text")
        st.write(text)

        nutrition = parse_nutrition(text)

        score = calculate_health_score(nutrition)
        st.subheader("🧮 Health Score")
        st.metric("Score (out of 100)", score)

        df = pd.DataFrame(list(nutrition.items()), columns=["Nutrient", "Value"])
        st.dataframe(df)

# ================== COMPARE PAGE ==================
elif page == "🔁 Compare Products":
    st.header("🔁 Compare Two Products")

    st.markdown("### 🅰️ Product A")
    a1, a2, a3 = st.columns(3)
    with a1:
        A_protein = st.number_input("A Protein", 0, 100, 5, key="a1")
        A_fat = st.number_input("A Fat", 0, 100, 10, key="a2")
    with a2:
        A_sugar = st.number_input("A Sugar", 0, 100, 5, key="a3")
        A_fiber = st.number_input("A Fiber", 0, 100, 3, key="a4")
    with a3:
        A_sodium = st.number_input("A Sodium", 0, 2000, 300, key="a5")

    st.markdown("### 🅱️ Product B")
    b1, b2, b3 = st.columns(3)
    with b1:
        B_protein = st.number_input("B Protein", 0, 100, 5, key="b1")
        B_fat = st.number_input("B Fat", 0, 100, 10, key="b2")
    with b2:
        B_sugar = st.number_input("B Sugar", 0, 100, 5, key="b3")
        B_fiber = st.number_input("B Fiber", 0, 100, 3, key="b4")
    with b3:
        B_sodium = st.number_input("B Sodium", 0, 2000, 300, key="b5")

    A = {"Protein": A_protein, "Fat": A_fat, "Sugar": A_sugar, "Sodium": A_sodium, "Fiber": A_fiber}
    B = {"Protein": B_protein, "Fat": B_fat, "Sugar": B_sugar, "Sodium": B_sodium, "Fiber": B_fiber}

    scoreA = calculate_health_score(A)
    scoreB = calculate_health_score(B)

    cA, cB = st.columns(2)

    with cA:
        st.subheader("🅰️ Product A")
        st.metric("Score", scoreA)

    with cB:
        st.subheader("🅱️ Product B")
        st.metric("Score", scoreB)

    if scoreA > scoreB:
        st.success("🏆 Product A is healthier")
    elif scoreB > scoreA:
        st.success("🏆 Product B is healthier")
    else:
        st.info("🤝 Both are equal")
