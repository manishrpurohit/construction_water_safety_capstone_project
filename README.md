# 🌊 Construction Water-Safety Classification Engine

An end-to-end Machine Learning and Natural Language Processing (NLP) application engineered to automatically classify, analyze, and detect water-related safety hazards in construction site incident reports.

---

## 🎯 Executive Summary & Problem Statement

Water-related hazards on construction sites—such as drownings, excavation flooding, trench cave-ins near high water tables, and heavy machinery submersion—represent high-severity safety risks. Manual processing of large volumes of OSHA safety reports can delay critical hazard mitigation.

This project delivers an automated NLP classification engine that processes unstructured incident narratives and event keywords. It categorizes reports into **Water-Safety Incidents** vs. **General Construction Incidents**, enabling safety compliance officers and site managers to prioritize risk responses.

---

## 🔄 End-to-End System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Raw Safety Reports & Incident Narratives                 │
│    (Excel Dataset / OSHA Incident Records)                  │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. NLP Preprocessing & Feature Engineering                  │
│    • Narrative Abstract & Keyword Concatenation             │
│    • Lowercasing, Stopword Removal & Count Vectorization    │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Machine Learning Model Pipeline                          │
│    • Logistic Regression, Linear SVM, Multinomial Naive Bayes│
│    • Hyperparameter Tuning & Cross-Validation               │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. Model Benchmarking & Serialization                       │
│    • Performance Evaluation (F1-Score, Precision, Recall)   │
│    • Serialized Artifacts (`model.pkl`, `vectorizer.pkl`)   │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. Web Application & REST API                               │
│    • Production Flask Backend (`app.py`)                    │
│    • Interactive Frontend Dashboard (`templates/index.html`)│
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 6. Multi-Cloud Deployment Ready                             │
│    • Render (Automated Blueprint) & AWS EC2 (Gunicorn WSGI) │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Pipeline & Preprocessing

- **Dataset:** `construction_water_safety_incidents.xlsx`
- **Text Feature Concatenation:** Merges incident abstracts with keyword metadata to preserve contextual signals:
  $$\text{Combined Input} = \text{Abstract} + \text{" "} + \text{Keywords}$$
- **Vectorization:** `CountVectorizer` converts cleaned text into numerical sparse feature matrices, filtering standard English stop words and building unigram/bigram vocabularies.

---

## 🤖 Model Evaluation & Comparison

Multiple algorithms were benchmarked on unseen test datasets:

| Model Architecture | Accuracy | Water Precision | Water Recall | Water F1-Score | Weighted F1-Score | Status |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Logistic Regression** | **High** | **High** | **High** | **Top Performer** | **Top Performer** | **Selected (Saved)** |
| **Linear SVM** | High | High | High | Competitive | High | Evaluated |
| **Multinomial Naive Bayes** | Moderate | High | Moderate | Good | Moderate | Evaluated |

- **Optimal Model:** `Logistic Regression` combined with `CountVectorizer` achieved superior class-balanced F1-Score and precision for water-related incident detection.
- **Serialization:** Saved to `model.pkl` and `vectorizer.pkl` for fast, real-time prediction.

---

## 💻 Web Application & REST API

The application features an intuitive Web Interface alongside a structured REST API for seamless integration.

### REST API Reference

`POST /predict`

#### Sample JSON Request:
```json
{
  "abstract": "Worker fell into flooded excavation pit during heavy rain on bridge pier foundation.",
  "keywords": "excavation flooding drown hazard"
}
```

#### Sample JSON Response:
```json
{
  "success": true,
  "prediction": 1,
  "probability": 0.942,
  "decision_value": 2.851
}
```

---

## 📁 Repository Structure

```
├── app.py                                  # Flask application backend with REST API
├── construction_water_safety.ipynb         # End-to-end ML notebook (EDA, training, evaluation)
├── construction_water_safety_incidents.xlsx # Primary incident dataset
├── model.pkl                               # Serialized ML classification model
├── vectorizer.pkl                          # Serialized text vectorizer
├── templates/
│   └── index.html                          # Interactive web frontend UI
├── requirements.txt                        # Production Python dependencies
├── Procfile                                # Gunicorn process file
├── render.yaml                             # Render Blueprint infrastructure file
├── .gitignore                              # Git ignore configuration
└── README.md                               # Project documentation
```

---

## ⚡ Quickstart (Local Execution)

1. **Clone Repository:**
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create Virtual Environment & Install Dependencies:**
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On Linux/macOS: source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Run Application:**
   ```bash
   python app.py
   ```
   Open `http://localhost:5000` in your browser.

---

## ☁️ Deployment Readiness

This application is fully production-ready and configured for cloud deployment:
- **Render:** Blueprint deployment via `render.yaml` or Web Service with `gunicorn app:app`.
- **AWS EC2:** Production WSGI deployment via Gunicorn and PuTTY/SSH terminal.
