# ⚠ Toxic Comment Detection using Deep Learning

## 📌 Project Overview

This project is a Deep Learning and Natural Language Processing (NLP) based web application used to detect toxic comments in real-time.

The application classifies comments as:

- Toxic
- Non-Toxic

The project uses:

- TensorFlow
- LSTM (Long Short-Term Memory)
- NLP preprocessing
- Streamlit dashboard

---

# 🚀 Features

✅ Real-time toxic comment prediction  
✅ Bulk prediction using CSV upload  
✅ Confidence score display  
✅ Prediction probability display  
✅ Interactive Streamlit dashboard  
✅ Download prediction results  
✅ Pie chart visualization  
✅ Deep Learning based classification  

---

# 🛠 Technologies Used

- Python
- TensorFlow
- Keras
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

# 🧠 Model Architecture

The project uses:

- Embedding Layer
- LSTM Layer
- Dense Layer
- Sigmoid Activation

for binary text classification.

---

# 📂 Dataset

Dataset contains comments labeled as:

- Toxic
- Non-Toxic

The dataset was preprocessed using NLP techniques such as:

- Lowercasing
- Tokenization
- Padding
- Text cleaning

---

# 📊 Model Performance

| Metric | Score |
|---|---|
| Accuracy | 94% |
| Precision | 92% |
| Recall | 90% |
| F1-Score | 91% |

---

# 📁 Project Structure

```bash
ToxicityProject/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── train.csv
│   └── test.csv
│
├── model/
│   ├── toxicity_model.h5
│   └── tokenizer.pkl
│
├── src/
│   ├── predict.py
│   ├── preprocess.py
│   └── eda.py
│
└── sample_comments.csv
```

---

# 🐍 Check Python Version

Run the following command:

```bash
python --version
```

Example output:

```bash
Python 3.12.0

```

# 🐍 Select Python Version in VS Code

1. Open the project folder in VS Code

2. Press:

```bash
Ctrl + Shift + P
```

3. Search for:

```bash
Python: Select Interpreter
```

4. Choose the Python version from your virtual environment:

```bash
.\venv\Scripts\python.exe
```

5. Verify the selected version in the bottom-right corner of VS Code.


# ▶ How to Run the Project

## Step 1: Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 2: Activate Virtual Environment

### Windows PowerShell

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

```bash
venv\Scripts\activate
```

---

## Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

---

## Step 4: Run Streamlit App

```bash
streamlit run app.py
```

---

# 📈 Application Features

## 🔹 Single Comment Prediction

Users can enter a single comment and predict toxicity in real-time.

---

## 🔹 Bulk CSV Prediction

Users can upload a CSV file containing multiple comments for bulk toxicity prediction.

---

## 🔹 Visualization Dashboard

The application displays:

- Toxic vs Non-Toxic distribution
- Confidence scores
- Prediction metrics

---

# 📸 Screenshots

Add screenshots of:

- Home Page
- Single Prediction
- CSV Upload
- Prediction Distribution Chart

---

# 🚀 Future Improvements

- BERT-based toxicity detection
- Multi-class toxicity classification
- Dark mode UI
- Sentiment analysis integration
- Real-time API deployment

---

# 👨‍💻 Developed Using

Deep Learning, NLP, TensorFlow and Streamlit