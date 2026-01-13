# House Price Prediction ML App 🏠📈

A simple **end-to-end machine learning web application** that predicts house prices based on key property features: location, square footage, number of bedrooms, and property age.

Built with **Flask**, **scikit-learn**, and a small custom dataset — perfect for learning/practicing ML pipelines, web deployment, and basic regression modeling.

## ✨ Features

- User-friendly web form to input property details
- Instant price prediction using a trained **Linear Regression** model
- Preprocessing pipeline: one-hot encoding for location + standard scaling for numerical features
- Input validation (valid locations, positive numbers)
- Built with Flask (lightweight & easy to deploy)

## 🗂 Project Structure

```
PriceHousePredictionML/
├── templates/
│   └── index.html          # Main HTML form page (nice modern design)
├── multi_house_price.csv   # Small dataset with 7 sample house records
├── predict.py              # Core script: data loading, model training, Flask app
├── .idea/                  # PyCharm config (git-ignored in production)
└── README.md
```

## ⚙️ Technologies Used

- **Python** 3.x
- **Flask** — web framework
- **scikit-learn** — ML pipeline, LinearRegression, preprocessing
- **pandas** & **NumPy** — data handling
- **HTML + CSS** — clean, responsive frontend form
- **Jinja2** — template rendering

## 📊 Dataset

- File: `multi_house_price.csv`
- Columns: `location`, `area` (sq ft), `bedroom`, `age` (years), `price` (target)
- Unique locations: Chicago, Atlanta, San Francisco, Addison
- Only **7 rows** — intentionally small for quick prototyping & demonstration
- Real stats example: prices range ~$500k – $760k, areas 1200–4000 sq ft

## 🚀 How to Run Locally

1. **Clone the repo**

   ```bash
   git clone https://github.com/rajeesing/PriceHousePredictionML.git
   cd PriceHousePredictionML
   ```

2. **(Optional but recommended) Create virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate    # Linux/Mac
   venv\Scripts\activate       # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install flask scikit-learn pandas numpy
   ```

   *(Note: Add a `requirements.txt` later with `pip freeze > requirements.txt`)*

4. **Run the app**

   ```bash
   python predict.py
   ```

5. Open your browser at:  
   **http://127.0.0.1:5000/** (or the port shown in terminal)

Enter property details → Get instant price prediction!

## 🔮 Model & Performance

- **Model**: Linear Regression (inside a scikit-learn Pipeline)
- **Preprocessing**:
  - `OneHotEncoder` for location (categorical)
  - `StandardScaler` for numerical features (area, bedrooms, age)
- Trained on the full small dataset (no split — demo purpose only)
- Next steps: larger dataset, cross-validation, try RandomForest/XGBoost, add metrics (R², RMSE)

## 🌟 Future Improvements

- Use a real large dataset (e.g. Ames Housing or Kaggle House Prices)
- Add more models & comparison
- Save/load trained model with joblib/pickle
- Deploy to Render, Vercel, Heroku, or Railway
- Add feature importance visualization
- Improve UI with Bootstrap/Tailwind + charts

## 📄 License

MIT License — feel free to use, modify, and learn from this project!

## 💬 Let's Connect

Built with ❤️ by [Rajeev](https://github.com/rajeesing)  
Feedback, suggestions, or collaborations? Open an issue or connect on LinkedIn!

#MachineLearning #DataScience #Python #Flask #ScikitLearn #HousePricePrediction
```

### Quick tips before committing:

- Upload a screenshot of your running app (form + a sample prediction) and replace the placeholder image link.
- Create a `requirements.txt` file with:
  ```
  flask
  scikit-learn
  pandas
  numpy
  ```
- If you rename `predict.py` to `app.py` (common convention), update the run command in README.
- Add badges later (stars, license, python version) once the repo grows.

This README makes your project look polished, professional, and beginner-friendly while showing good ML/web dev practices. Push it and share on LinkedIn again — it'll look much better now! 🚀
