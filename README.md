# 🎯 Student Performance Predictor  

🚀 **Live Web App:** [https://performance-predictor-356f.onrender.com/](https://performance-predictor-356f.onrender.com/)  

Predict your academic performance using Machine Learning!  
This web app uses a Ridge Regression model trained on study patterns, past scores, and lifestyle data to forecast your expected performance index.

---

## 🧠 Project Overview

This project is a complete **end-to-end Machine Learning + Flask web application** that predicts a student's final performance score based on several parameters such as:
- 📚 **Hours Studied per Day**  
- ⚽ **Extracurricular Activities (Yes/No)**  
- 🧮 **Previous Scores**  
- 😴 **Sleep Hours per Day**  
- 📘 **Sample Question Papers Practiced**

Built with a clean, responsive frontend and deployed live using **Render**, the app gives instant, data-driven insights into your predicted academic score.

---

## 🧩 Tech Stack

### 💻 Frontend
- **HTML5**, **CSS3**, **JavaScript**
- Responsive UI with glowing visuals and a modern gradient theme

### ⚙️ Backend
- **Flask** (Python web framework)
- **Gunicorn** (for production deployment)

### 🧮 Machine Learning
- **Pandas**, **NumPy**, **Scikit-Learn**
- **Ridge Regression Model** (trained and serialized as `ridge.pkl`)
- **StandardScaler** (saved as `scaler.pkl` for input preprocessing)

### ☁️ Deployment
- **Render** — free and easy cloud hosting for Flask apps  
  *(no credit card required!)*

---

## 🧰 Project Structure

student-performance-predictor/
├── application.py # Flask backend
├── models/
│ ├── ridge.pkl # Trained Ridge Regression model
│ └── scaler.pkl # StandardScaler object
├── templates/
│ ├── index.html # Homepage
│ ├── form.html # Input form for user data
│ └── result.html # Results display page
├── static/
│ ├── style.css # Custom styles
│ └── script.js # Optional JS logic
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## ⚡ How It Works

1. User lands on the homepage and clicks **Start Prediction 🚀**  
2. They fill in their study and lifestyle details on the form page  
3. Flask collects input → scales it using the saved **StandardScaler**  
4. The **Ridge Regression** model predicts the score  
5. The final result is shown beautifully on the **results page**

✨ *If the predicted score is over 100, the app celebrates your success with a special message!*  

---

## 🧪 Model Training Summary

The model was trained on a custom dataset (`Student_Performance.csv`) using:
- **Feature Scaling** via `StandardScaler`
- **Regression Models:** Linear, Lasso, Ridge, ElasticNet
- **Evaluation Metrics:** MAE, MSE, R² Score

After comparison, **Ridge Regression** was chosen for deployment based on performance and stability.

---

## 🚀 Run Locally

Clone the repository:
git clone https://github.com/Icebabie/student-performance-predictor.git
cd student-performance-predictor

Create and activate a virtual environment:
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt

Run the Flask app:
python application.py

Visit the app locally at http://127.0.0.1:5000/

## 🌈 Screenshots
<img width="1914" height="1079" alt="image" src="https://github.com/user-attachments/assets/659c5fa2-ef65-4122-8d21-f9cffe4a29ae" />
<img width="1914" height="1079" alt="image" src="https://github.com/user-attachments/assets/893cde9d-9c9b-430d-b1b2-30a04eb7837e" />
<img width="1914" height="1079" alt="image" src="https://github.com/user-attachments/assets/fa4ad43e-01f6-4eba-9466-c32ab49bca6d" />

