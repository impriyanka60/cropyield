🌾 Crop Yield Prediction using Machine Learning & FAO Dataset

This project predicts crop yield (hg/ha) based on environmental and agricultural factors such as rainfall, pesticide usage, temperature, crop type, region, and year.
The objective is to support precision agriculture and decision-making for improved productivity.

🚀 This is an end-to-end Data Science project — from dataset cleaning & machine learning model training to interactive Streamlit deployment.

🔗 Live Web App

👉 (Add your Streamlit link here after deployment)

https://your-streamlit-app-link

📌 Features
Feature	Description
🌾 Crop Yield Prediction	Predicts yield in hg/ha and tons/ha
📍 Region & Crop Input	Select Area + Crop from dropdown
🌦 Climate Parameters	Rainfall, Temperature, Year
🧪 Pesticide Effect Analysis	Input pesticide quantity (tonnes)
🔍 AI Insights	Advisory based on climate and chemical usage
📊 ML Model	Random Forest regression + preprocessing pipeline
🌐 Deployment	Hosted on Streamlit Cloud with public access
📂 Tech Stack
Layer	Technology
Programming	Python
Data Source	FAO crop production dataset (yield_df.csv)
ML Model	Random Forest Regressor
Preprocessing	OneHotEncoder, StandardScaler, ColumnTransformer
App Framework	Streamlit
Deployment	Streamlit Community Cloud
Storage	GitHub repository
📊 Model Performance
Metric	Score
R² Score	0.9878
MAE	3454.51 hg/ha
RMSE	9421.32 hg/ha

➡ The model demonstrates excellent predictive capability and generalizes very well.

📁 Project Structure
📦 Crop-Yield-Prediction
│
├── notebook.ipynb                 # Model training, EDA & export
├── streamlit_app.py               # Streamlit web application
├── yield_df.csv                   # Dataset (cleaned FAO dataset)
├── models/
│     └── crop_yield_pipeline.pkl  # Trained ML model
├── requirements.txt               # Required Python libraries
└── README.md                      # Project documentation

⚙️ Installation & Run Locally
1️⃣ Clone the Repository
git clone https://github.com/your-username/crop-yield-prediction.git
cd crop-yield-prediction

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run Streamlit App
streamlit run streamlit_app.py

🚀 Deployment (Streamlit Cloud)

Push all project files to GitHub

Add requirements.txt

Go to https://share.streamlit.io

Deploy repository → select streamlit_app.py

📌 Dataset Details

The dataset file yield_df.csv contains:

Column	Meaning
Area	Region / Country
Item	Crop type
Year	Year of production
average_rain_fall_mm_per_year	Annual rainfall
pesticides_tonnes	Pesticide consumption
avg_temp	Average temperature
hg/ha_yield	Target variable (yield in hectograms per hectare)
🏆 Key Insights

Crop yield strongly correlates with rainfall, pesticide usage, and temperature

Data-driven ML approaches can assist precision agriculture

Developed app helps stakeholders estimate yield and make informed farming decisions

📌 Future Scope

🔹 Fertilizer recommendation system
🔹 Weather API for real-time climate data
🔹 SHAP explainability dashboard
🔹 Multi-language farmer UI (Hindi, Marathi, English)
🔹 Mobile-responsive UI

👨‍💻 Author

Your Name
🎓 Data Science / Machine Learning Aspirant
🌐 Portfolio / LinkedIn: (Add your link here)

⭐ Contribution

Pull requests are welcome — feel free to open an issue to suggest features or enhancements.

🛡 License

MIT License