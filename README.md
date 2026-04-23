# Phone Price Prediction

End-to-end ML project predicting mobile phone prices from real-world industry data.
Focused on data understanding, feature engineering, and production deployment.

🔗 **[Live App](https://phonepricepredictionproject.onrender.com)**

---

<img width="798" height="745" alt="Screenshot 2026-01-24 130951" src="https://github.com/user-attachments/assets/ca95f452-2479-4401-8a84-e5e5e329123a" />
<img width="844" height="867" alt="Screenshot 2026-01-24 130929" src="https://github.com/user-attachments/assets/cd3dba1d-4b43-4b4b-bb7b-b686cdd25b11" />


## Problem
Predict the price range of a mobile phone from 15+ hardware and software features:
RAM, storage, battery, CPU specs, camera, connectivity, and more.

---

## Pipeline

```
Raw Noisy Data
      │
      ▼
Data Cleaning & EDA
      │
      ▼
Feature Engineering
      │
      ▼
Model Training (ANN → XGBoost → CatBoost)
      │
      ▼
Flask Web App → Deployed on Render
```

---

## Data Challenges
Real-world data is never clean. This project involved:
- Handling missing and inconsistent values with domain reasoning
- Fixing data type mismatches and noisy entries
- Feature selection to reduce overfitting without losing signal

---

## Models & Results

| Model | Notes |
|---|---|
| ANN | Underperformed on this tabular dataset |
| XGBoost | Strong baseline |
| CatBoost | Best generalization — **~84% accuracy** |

Achieved ~84% accuracy on noisy, real-world data without data leakage.

---

## Tech Stack
Python · Pandas · NumPy · Scikit-learn · XGBoost · CatBoost · Flask · HTML

---

## Project Structure
```
├── app.py              # Flask web app
├── model.pkl           # Trained CatBoost model
├── requirements.txt
├── templates/          # HTML frontend
└── .gitignore
```
```

---

⭐ If you found this project useful, feel free to star the repository!


