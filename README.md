# Disease Prediction System

## Project Overview

This is a Machine Learning project that predicts whether a person has a disease based on input features like age, fever, cough, and diabetes.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Flask

---

## Project Structure

```
Disease_Prediction_System/
│
├── data.csv
├── model.py
├── app.py
├── requirements.txt
├── Dockerfile
└── model.pkl
```

---

## Steps to Run the Project

### 1. Install Dependencies

```
pip install pandas numpy==1.24.3 scikit-learn flask
```

---

### 2. Train the Model

```
python model.py
```

---

### 3. Run the API

```
python app.py
```

---

### 4. Test the API

```
curl -X POST http://127.0.0.1:5000/predict ^
-H "Content-Type: application/json" ^
-d "{\"age\":45,\"fever\":1,\"cough\":1,\"diabetes\":0}"
```

---

## Output

```
{"prediction": "Disease Detected"}
```

---

## Model

* Logistic Regression

---

