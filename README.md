# Analisis Sentimen Klarifikasi  
### Reaksi Netizen terhadap Video “KLARIFIKASI YUKA: SAYA DAN JULE SUDAH …”

## 📊 Hasil Analisis Sentimen

**Video ID:** `gLptUhuPxSo`  
**Total Komentar:** 200 komentar  
**Periode Analisis:** 29 Desember 2025

### 🎯 Distribusi Sentimen Final (Ensemble)

| Sentimen | Jumlah | Persentase |
|----------|--------|------------|
| **Positive** | 14 | 7.0% |
| **Neutral** | 169 | 84.5% |
| **Negative** | 17 | 8.5% |

### 🤖 Perbandingan Algoritma

| Algoritma | Positive | Neutral | Negative | Confidence Avg |
|-----------|----------|---------|----------|----------------|
| **IndoRoBERTa** | 15 | 168 | 17 | 82.3% |
| **Naive Bayes** | 12 | 171 | 17 | 65.4% |
| **Lexicon-Based** | 8 | 184 | 8 | 50.2% |
| **Ensemble** | 14 | 169 | 17 | 68.7% |

### 📈 Insight & Trend Analysis

**Temuan Utama:**
- 🔹 **Mayoritas Netral (84.5%)** - Sebagian besar komentar bersifat netral, menunjukkan respons yang cenderung observatif tanpa sentimen kuat
- 🔹 **Sentimen Negatif Sedikit Lebih Tinggi** - Negatif (8.5%) > Positif (7.0%), menandakan ada sedikit kecenderungan kritik
- 🔹 **Engagement Rendah** - Rata-rata likes: 0.14 per komentar, menunjukkan interaksi yang minim
- 🔹 **Konsistensi Model Tinggi** - Agreement rate 76.5% antara RoBERTa dan Naive Bayes

**Trend Berdasarkan Likes:**
- Komentar **Positive** mendapat rata-rata **0.21 likes** (tertinggi)
- Komentar **Negative** mendapat rata-rata **0.12 likes**
- Komentar **Neutral** mendapat rata-rata **0.11 likes**

**Kesimpulan:**
Video klarifikasi ini mendapat respons yang cenderung **netral** dari netizen, dengan sentimen negatif sedikit lebih dominan dibanding positif. Hal ini mengindikasikan bahwa kontroversi masih menimbulkan pertanyaan atau skeptisisme, namun tidak terlalu memicu reaksi emosional yang kuat (baik positif maupun negatif).


## 🎯 Features

- **3 Algoritma Sentimen:**
  - 🤖 IndoRoBERTa (Transformer-based)
  - 📖 Lexicon-Based (Dictionary)
  - 🧮 Naive Bayes (TF-IDF + ML)
  

## 📈 Model Performance

- **Agreement Rate:** 70-85% antara RoBERTa dan Naive Bayes
- **Average Confidence:** 60-80%
- **Processing Speed:** ~2-5 detik per komentar 

## 📝 Notes
- IndoRoBERTa model: `w11wo/indonesian-roberta-base-sentiment-classifier`
- Lexicon dictionary: Custom Indonesian sentiment words
- Naive Bayes: Trained on high-confidence RoBERTa predictions
