# 🥗 NutriVision – Smart Food Analyzer

NutriVision is a **Streamlit-based HealthTech application** that analyzes food nutrition data and tells whether a product is healthy or not.  
It provides **health score, body impact analysis, gym recommendation, smart advice, charts, comparison, and PDF report generation**.

---

## 🚀 Features

✅ Single Product Nutrition Analysis  
✅ Image-based Nutrition Analysis (OCR)  
✅ Health Score (0–100)  
✅ Smart Health Advice (AI logic based)  
✅ Body Impact Analysis (Heart, Brain, Muscles, Digestion, Weight)  
✅ Interactive Charts (Bar & Pie)  
✅ Healthier Alternative Suggestions  
✅ Compare Two Products  
✅ Download Health Report as PDF  
✅ Professional Sidebar UI  

---

## 🖼️ Screens / Pages

- 🏠 Home Page (About Nutrition & App)
- 🥗 Single Product Analyzer
- 📷 Image Analyzer (Upload food label)
- 🔁 Compare Two Products

---

## 🧠 How Health Score Works

We start from **100 points** and subtract points if:

- Sugar is too high
- Fat is too high
- Sodium is too high
- Protein is low
- Fiber is low

Final result:
- 🟢 80–100 → Healthy
- 🟡 60–79 → Okay occasionally
- 🔴 Below 60 → Not recommended

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- EasyOCR / Tesseract (OCR)
- ReportLab (PDF generation)

---

## 📂 Project Structure
NutriVision/
├── app.py
├── analyzer.py
├── ocr.py
├── scorer.py
├── advisor.py
├── alternatives.py
├── gym_advisor.py
├── body_impact.py
├── pdf_report.py
├── assets/
│ └── body.png
├── requirements.txt
├── README.md


⚙️ Installation & Run

1️⃣ Clone the repository

```terminial
git clone https://github.com/yadav148/NutriVision.git
cd NutriVision

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Run the app
streamlit run app.py
📄 PDF Report Feature

After analyzing a product, you can:
Click Generate PDF Report
And a file NutriVision_Report.pdf will be generated.

🎯 Use Cases
-Gym & fitness users
-Health-conscious people
-Students learning AI + Data Analytics
-Final year project demo

👨‍💻 Author
Made with ❤️ by (Avishkar yadav)

⭐ If you like this project, give it a star on GitHub!
