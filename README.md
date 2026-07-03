<div align="center">

# 🛢️ Analisis Sentimen Ulasan Aplikasi MyPertamina

**Studi Komparatif: Random Forest · LSTM · IndoBERT**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org)
[![HuggingFace](https://img.shields.io/badge/🤗_Transformers-FFD21E?style=for-the-badge)](https://huggingface.co)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://tensorflow.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Notebook](https://img.shields.io/badge/Jupyter-Google_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com)


</div>

---

## 📌 Tentang Proyek

Proyek ini membangun dan membandingkan tiga sistem **analisis sentimen** berbahasa Indonesia untuk mengklasifikasikan ulasan pengguna aplikasi **MyPertamina** (Google Play Store) ke dalam tiga kelas:

| Label | Deskripsi |
|:---:|---|
| 😊 **Positive** | Pengguna puas dengan aplikasi |
| 😐 **Neutral** | Ulasan tidak berpihak / netral |
| 😞 **Negative** | Pengguna tidak puas / melaporkan masalah |

### Mengapa MyPertamina?
Aplikasi MyPertamina adalah platform digital Pertamina yang digunakan jutaan warga Indonesia untuk pembelian BBM bersubsidi. Memahami sentimen pengguna secara otomatis sangat berguna untuk **meningkatkan layanan** dan **mendeteksi keluhan** secara cepat.

---

## 📊 Dataset

| Atribut | Detail |
|---|---|
| **Sumber** | Google Play Store — `com.dafturn.mypertamina` |
| **Total Data** | ≈ 10.000 ulasan |
| **Bahasa** | Indonesia (termasuk slang & kata alay) |
| **Distribusi Awal** | Positive: 5.289 · Negative: 4.235 · Neutral: 476 |
| **Periode** | Data terbaru hingga April 2026 |

> ⚠️ **Class Imbalance**: Kelas `neutral` hanya ~4.7% dari total data — diatasi dengan **augmentasi sinonim**.

---

## 🗺️ Alur Proyek

```mermaid
flowchart TD
    A[Scraping Google Play Store - 10.000 ulasan MyPertamina] --> B[Text Preprocessing - Cleaning, Normalisasi Slang, Reduce Chars]
    B --> C{Percabangan Pipeline}

    C -->|Stemming + Stopword| D[data_for_exp1.csv]
    C -->|Tanpa Stemming| E[data_for_exp2_3.csv]

    E --> F[Augmentasi Kelas Neutral - Synonym Replacement 3x]

    D --> G[Eksperimen 1 - Random Forest + TF-IDF]
    F --> H[Eksperimen 2 - LSTM + Word Embedding]
    F --> I[Eksperimen 3 - IndoBERT Fine-tuning]

    G --> J[Evaluasi dan Perbandingan Model]
    H --> J
    I --> J

    style A fill:#4A90D9,color:#fff
    style B fill:#7B68EE,color:#fff
    style C fill:#F5A623,color:#fff
    style D fill:#27AE60,color:#fff
    style E fill:#27AE60,color:#fff
    style F fill:#E67E22,color:#fff
    style G fill:#2ECC71,color:#fff
    style H fill:#3498DB,color:#fff
    style I fill:#9B59B6,color:#fff
    style J fill:#E74C3C,color:#fff
```

---

## ⚗️ Tiga Eksperimen

### 🌲 Eksperimen 1 — Random Forest + TF-IDF
> *Machine Learning Klasik sebagai Baseline*

- **Preprocessing**: Stemming (Sastrawi) + Stopword Removal + TF-IDF (`max_features=5000`)
- **Model**: `RandomForestClassifier(n_estimators=100)`
- **Split**: 80:20 stratified
- **Output**: `random_forest_model.joblib`, `tfidf_vectorizer1.joblib`

---

### 🧠 Eksperimen 2 — LSTM + Word Embedding
> *Deep Learning untuk Memahami Urutan Kata*

- **Preprocessing**: Tokenisasi Keras + Padding (max 100 token)
- **Arsitektur**:
  ```
  Embedding(10.000, 150)
      → SpatialDropout1D(0.2)
      → LSTM(64, dropout=0.2)
      → Dense(32, relu)
      → Dropout(0.2)
      → Dense(3, softmax)
  ```
- **Training**: 10 epoch · batch 64 · Adam · class_weight balanced
- **Output**: `sentiment_lstm_model.h5`

---

### 🤖 Eksperimen 3 — IndoBERT Fine-tuning ⭐ SOTA
> *Transfer Learning dengan BERT Berbahasa Indonesia*

- **Model Dasar**: [`indobenchmark/indobert-base-p1`](https://huggingface.co/indobenchmark/indobert-base-p1)
- **Framework**: PyTorch + Hugging Face `Trainer`
- **Konfigurasi Training**:
  ```
  Epochs       : 4
  Batch Size   : 16
  Learning Rate: 1e-5
  Warmup Steps : 500
  Weight Decay : 0.01
  Max Length   : 128 token
  Split        : 90:10 stratified
  ```
- **Output**: `./indobert_sentiment_model/`

---

## 🔧 Preprocessing Pipeline

```
Raw Text (ulasan Google Play)
    │
    ▼
1. Base Cleaning        ── Hapus URL, karakter non-alfabet, lowercase
    │
    ▼
2. Normalisasi Slang    ── "gak" → "tidak", "bgt" → "banget" (slang.csv)
    │
    ▼
3. Reduce Repeated Chars── "baaagus" → "baagus"
    │
    ├──► [Exp 1] Stemming (Sastrawi) + Stopword Removal
    │
    └──► [Exp 2 & 3] Synonym Replacement Augmentation (kelas Neutral)
```

---

## 📂 Struktur Direktori

```
ProyekAnalisisSentimen/
│
├── 📓 ANALISIS_SENTIMEN_GEVINTAAPRILIA.ipynb   # Notebook utama
│
├── 🐍 scraping_ulasan_mypertamina.py           # Script scraping otomatis
├── 🐍 extract_notebook.py                      # Utility ekstrak notebook
│
├── mypertamina_final_10k.csv                   # Dataset mentah (10k ulasan)
├── slang.csv                                   # Kamus slang → formal
├── data_for_exp1.csv                           # Data Eksperimen 1
├── data_for_exp2_3.csv                         # Data Eksperimen 2 & 3
├── df_mypertamina_reviews_augmented.csv        # Data pasca augmentasi
│
├── 🖼️ screenshots/                             # Visualisasi & output plot
│
└── 📋 requirements.txt                         # Dependensi Python
```

---

## 🚀 Cara Menjalankan

### 1. Clone Repository
```bash
git clone https://github.com/<username>/ProyekAnalisisSentimen.git
cd ProyekAnalisisSentimen
```

### 2. Install Dependensi
```bash
pip install -r requirements.txt
```

### 3. Jalankan Notebook

Buka di **Google Colab** (direkomendasikan — terutama untuk Exp 3 yang butuh GPU):

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/)

Atau jalankan secara lokal:
```bash
jupyter notebook ANALISIS_SENTIMEN_GEVINTAAPRILIA.ipynb
```

### 4. (Opsional) Scraping Ulasan Baru
```bash
python scraping_ulasan_mypertamina.py
```

> 💡 Scraping dilengkapi sistem **checkpoint otomatis** — jika terputus, tinggal jalankan ulang dan akan melanjutkan dari titik terakhir.

---

## 🛠️ Tech Stack

| Kategori | Library |
|---|---|
| **Scraping** | `google-play-scraper` |
| **Data Handling** | `pandas`, `numpy` |
| **NLP Bahasa Indonesia** | `Sastrawi`, kamus slang kustom |
| **ML Klasik** | `scikit-learn` |
| **Deep Learning** | `TensorFlow` / `Keras` |
| **Transfer Learning** | `PyTorch`, `Hugging Face Transformers` |
| **Evaluasi** | `scikit-learn` (classification report) |
| **Visualisasi** | `matplotlib`, `seaborn` |

---

## 📈 Evaluasi Model

Semua model dievaluasi menggunakan metrik standar NLP:

| Metrik | Formula |
|---|---|
| **Accuracy** | Prediksi benar / Total prediksi |
| **Precision** | TP / (TP + FP) per kelas |
| **Recall** | TP / (TP + FN) per kelas |
| **F1-Score** | 2 × (Precision × Recall) / (Precision + Recall) |

Evaluasi dilakukan per kelas (`negative`, `neutral`, `positive`) menggunakan `classification_report` dari Scikit-learn.

---

## 💡 Highlights Teknis

- ✅ **Data Scraping Otomatis** dengan checkpoint — tahan terhadap gangguan koneksi
- ✅ **Normalisasi Slang** menggunakan kamus kustom bahasa Indonesia informal
- ✅ **Augmentasi Data** dengan synonym replacement domain-spesifik MyPertamina
- ✅ **Class Weight Balancing** pada LSTM untuk menangani imbalanced dataset
- ✅ **Studi Komparatif** dari tiga generasi model NLP (ML → DL → Transformer)
- ✅ **IndoBERT** — model BERT yang dilatih khusus untuk bahasa Indonesia

---

## 👤 Author

**Gevinta Aprilia**

---

<div align="center">

*Dibuat dengan ❤️ untuk keperluan pembelajaran Machine Learning & NLP*

</div>
