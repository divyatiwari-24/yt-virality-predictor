<div align="center">

# 🎯 YouTube Virality Predictor

**Predict YouTube video performance using Machine Learning, NLP, and Computer Vision**

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-CV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![YouTube API](https://img.shields.io/badge/YouTube-Data%20API%20v3-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://developers.google.com/youtube)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

<br/>

> *YouTube creators spend hours optimizing titles and thumbnails - but what actually drives views?*  
> This project answers that question with **data, not guesswork.**

</div>

---

## 📌 Overview

This project builds an **interpretable ML pipeline** that analyzes video titles and thumbnails to identify patterns associated with higher view counts. Instead of treating virality as a black box, every feature is measurable and every prediction is explainable.

```
YouTube Channel  →  Data Collection  →  Feature Engineering  →  Linear Regression  →  Insights
```

The system combines:
- 📡 **YouTube Data API v3** — for real-world data collection
- 🧠 **NLP** — to extract signals from video titles
- 👁️ **OpenCV** — to analyze thumbnail visuals
- 📊 **Scikit-Learn** — for modeling and evaluation

---

## 🚀 Features

<details>
<summary><strong>📥 Data Collection</strong></summary>

- Fetches video metadata from any public YouTube channel
- Extracts: Video Title, Thumbnail URL, View Count, Video ID

</details>

<details>
<summary><strong>🧠 NLP-Based Title Analysis</strong></summary>

| Feature | Description |
|---|---|
| `title_length` | Number of characters in the title |
| `is_question` | Whether the title ends with a `?` |
| `all_caps_ratio` | Percentage of fully capitalized words |
| `curiosity_score` | Presence of curiosity-triggering words |

</details>

<details>
<summary><strong>👁️ Computer Vision Thumbnail Analysis</strong></summary>

| Feature | Description |
|---|---|
| `thumbnail_brightness` | Average pixel brightness of the thumbnail |
| `face_count` | Number of faces detected via Haar Cascades |

</details>

<details>
<summary><strong>📊 Machine Learning</strong></summary>

- Log transformation of view counts to handle skew
- Linear Regression with interpretable coefficients
- Evaluation via R² Score and Mean Squared Error

</details>

---

## 🏗️ Architecture

```
YouTube Channel
      │
      ▼
 Data Collection  (YouTube Data API v3)
      │
      ▼
Feature Engineering
 ┌────────────────┬────────────────┐
 │  NLP Features  │   CV Features  │
 │  ────────────  │  ────────────  │
 │  title_length  │  brightness    │
 │  is_question   │  face_count    │
 │  all_caps      │                │
 └────────────────┴────────────────┘
      │
      ▼
 Dataset (CSV)
      │
      ▼
 Linear Regression
      │
      ▼
 Prediction + Feature Interpretation
```

---

## 📂 Repository Structure

```
yt-virality-predictor/
│
├── data/
│   ├── youtube_raw_data.csv       # Raw API data
│   └── youtube_features.csv       # Engineered features
│
├── src/
│   ├── data_collection.py         # YouTube API fetcher
│   ├── feature_engineering.py     # NLP + CV feature extraction
│   └── train_model.py             # Model training & evaluation
│
├── .env                           # API key (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.8+ |
| Data | Pandas, NumPy |
| Computer Vision | OpenCV, Pillow |
| Machine Learning | Scikit-Learn |
| API | Google API Python Client |
| Config | Python-Dotenv |

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/divyatiwari-24/yt-virality-predictor.git
cd yt-virality-predictor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

**Activate:**

```bash
# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your API Key

Create a `.env` file in the project root:

```env
YOUTUBE_API_KEY=your_api_key_here
```

> 💡 Get a free API key from the [Google Cloud Console](https://console.cloud.google.com/). Enable the **YouTube Data API v3**.

---

## ▶️ Usage

Run the pipeline in three steps:

```bash
# Step 1 — Collect video data from YouTube
python src/data_collection.py

# Step 2 — Extract NLP and CV features
python src/feature_engineering.py

# Step 3 — Train and evaluate the model
python src/train_model.py
```

---

## 📊 Example Output

```
================ MODEL PERFORMANCE ================
Mean Squared Error (MSE): 0.1824
R² Score:                 0.3840
===================================================

============= FEATURE IMPORTANCE ==================
thumbnail_brightness  : +0.4510
face_count            : +0.3010
is_question           : +0.2140
all_caps_ratio        : +0.1150
title_length          : -0.0082
===================================================
```

### Key Takeaways

- 🌟 **Brighter thumbnails** correlate positively with higher views
- 👤 **Faces in thumbnails** tend to increase engagement
- ❓ **Question-based titles** generate curiosity and clicks
- ✂️ **Overly long titles** may slightly hurt performance

---

## 📚 ML Concepts Applied

- Feature Engineering from raw text and images
- Logarithmic Target Transformation
- Linear Regression & Coefficient Interpretation
- Computer Vision with Haar Cascade Classifiers
- Natural Language Processing
- Explainable AI (XAI) principles

---

## 🔮 Roadmap

- [ ] Random Forest Regressor
- [ ] XGBoost for boosted performance
- [ ] Thumbnail emotion detection
- [ ] Title sentiment analysis
- [ ] Deep learning-based virality model
- [ ] Streamlit dashboard
- [ ] Real-time prediction API

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👩‍💻 Author

**Divya Tiwari**  
B.Tech CSE Student · Machine Learning Enthusiast · Aspiring AI Engineer

[![GitHub](https://img.shields.io/badge/GitHub-divyatiwari--24-181717?style=flat&logo=github)](https://github.com/divyatiwari-24)

---

<div align="center">

*If you found this project useful, please consider giving it a ⭐ - it really helps!*

</div>
