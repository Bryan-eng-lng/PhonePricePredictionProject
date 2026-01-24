# 📱 Phone Price Prediction Project

## 📌 Overview
This project is a **real-world Machine Learning application** that predicts mobile phone prices based on multiple hardware and software features.

Instead of using a clean, toy dataset, this project was intentionally built on a **messy, uncleaned real-world dataset** to simulate the actual challenges faced by ML engineers in industry.

The goal was not just accuracy — but **professional data understanding, preprocessing, feature engineering, model selection, and deployment**.

<img width="798" height="745" alt="Screenshot 2026-01-24 130951" src="https://github.com/user-attachments/assets/ca95f452-2479-4401-8a84-e5e5e329123a" />
<img width="844" height="867" alt="Screenshot 2026-01-24 130929" src="https://github.com/user-attachments/assets/cd3dba1d-4b43-4b4b-bb7b-b686cdd25b11" />


---

## 🧠 Problem Statement
Predict the **price range of a mobile phone** using features such as:
- RAM
- Internal storage
- Battery capacity
- CPU specifications
- Camera details
- Connectivity features
- And more (15+ features)

---

## 🧹 Data Cleaning & Understanding
Real-world data is never perfect.  
This project involved:

- Handling missing and inconsistent values carefully  
- Avoiding blind filling (mean/median without reasoning)  
- Understanding **feature relationships**
  - Example: CPU cores depend on CPU brand  
- Fixing data types and inconsistencies  
- Removing noise while preserving useful information  

This phase alone contributed significantly to model performance.

---

## 🛠 Feature Engineering
- Encoding categorical variables
- Scaling numerical features where required
- Reducing overfitting through thoughtful feature selection
- Learning from mistakes and iterating (important part of the process)

---

## 🤖 Models Implemented
The following models were experimented with:

- Artificial Neural Network (ANN) – did not perform well on this dataset
- **XGBoost** – strong baseline performance
- **CatBoost** – reduced overfitting and improved generalization

### ✅ Best Result
- **~84% accuracy** on noisy, real-world data  
- Achieved without data leakage or unrealistic preprocessing

---

## 🚀 Deployment
This project is **fully deployed** using **Flask**.

### Challenges Faced:
- First-time deployment issues
- Handling 15+ input features
- Input validation
- Model loading errors
- Environment and dependency mismatches

Deployment took ~6 hours and involved multiple failures — a realistic engineering experience.

---

## 🧰 Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- XGBoost
- CatBoost
- Flask
- HTML (Templates)
- Git & GitHub

---

## 📂 Project Structure
├── app.py
├── model.pkl
├── requirements.txt
├── templates/
├── .gitignore


---

## 🎯 Key Learnings
- Real-world ML is more about **data understanding** than models
- Deployment is a skill on its own
- Mistakes are part of engineering
- Clean code + documentation matter

---

## 🙏 Acknowledgements
Special thanks to **Nitish Sir (CampusX)** for the deployment guidance that helped me understand Flask deployment concepts.

---

⭐ If you found this project useful, feel free to star the repository!


