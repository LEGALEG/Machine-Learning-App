<img src="assets/logo-uny.png" alt="Logo UNY" height="44" align="right">
<img src="assets/app-logo-tile.png" alt="Logo BAHLIL" height="44" align="right">
<h1>BAHLIL APP</h1>

**Basis Algoritma Handal Layanan Inteligensi Lengkap**

> Temukan makna di setiap data.

BAHLIL adalah aplikasi web untuk mempelajari dan menerapkan machine learning.
Pengguna dapat menganalisis data **Supervised Learning** (klasifikasi dan regresi)
dan **Unsupervised Learning** (clustering) tanpa menulis kode: unggah CSV, pilih
fitur dan algoritma, atur parameter, lalu lihat dan unduh hasilnya.

Aplikasi ini dirancang agar mudah dipahami, termasuk oleh pengguna yang baru
mengenal machine learning.

- **Aplikasi online:** [Buka BAHLIL APP](https://machine-learning-app-az4sux8itur5dmlkmgpk8c.streamlit.app/)
- **Repositori:** [LEGALEG/Machine-Learning-App](https://github.com/LEGALEG/Machine-Learning-App)
- **Tujuan:** tugas Project-Based Learning, Machine Learning Model Deployment

## Fitur

| Halaman | Isi |
| --- | --- |
| Home | Pengenalan BAHLIL APP, penjelasan dan rumus tiap algoritma, alur penggunaan, anggota kelompok |
| Upload Data | Upload CSV atau dataset contoh, preview, jumlah observasi dan variabel, missing values, baris duplikat, info kolom, statistik deskriptif, histogram, boxplot|
| Supervised Learning | Pilih target, fitur, jenis tugas, algoritma, parameter, dan proporsi data uji; metrik, interpretasi, visualisasi, unduh prediksi|
| Unsupervised Learning | Pilih fitur, algoritma, dan parameter; metrik, interpretasi, PCA 2D, ukuran dan profil cluster, unduh hasil |
| Results | Ringkasan hasil terakhir, parameter model, dan unduh CSV|

## Algoritma

| Jenis | Algoritma | Metrik | Visualisasi |
| --- | --- | --- | --- |
| Klasifikasi | SVM (SVC) | Accuracy, precision, recall, F1 (macro)| Confusion matrix |
| Regresi | Regresi Polinomial, SVM (SVR) | MAE, RMSE, R² | Aktual vs prediksi, residual |
| Clustering | Mean Shift, DBSCAN | Silhouette, Davies-Bouldin, Calinski-Harabasz | PCA 2D, ukuran cluster |

## Batasan input

- Format CSV
- Ukuran maksimal 5 MB dan 5.000 baris
- Maksimal 30 fitur ditambah 1 kolom target
- Clustering hanya menerima fitur numerik

Hasil analisis hanya tersimpan selama sesi berjalan. Hasil hilang jika halaman di-refresh atau dataset diganti.

## Cara menjalankan di komputer

```bash
git clone https://github.com/LEGALEG/Machine-Learning-App.git
cd Machine-Learning-App
pip install -r requirements.txt
streamlit run app.py
```

## Cara memakai

1. Buka **Upload Data**, unggah CSV atau pilih dataset contoh di folder `data/`.
2. Buka **Supervised Learning** atau **Unsupervised Learning**, atur pilihan di panel kiri.
3. Klik **Jalankan model** atau **Jalankan clustering**
4. Lihat hasil di panel kanan, lalu unduh CSV di tab hasil atau di halaman **Results**.

## Dataset contoh

| File | Untuk | Sumber |
| --- | --- | --- |
| `klasifikasi_breast_cancer.csv` | Klasifikasi (target `diagnosis`) | Breast Cancer Wisconsin (Diagnostic), via scikit-learn |
| `regresi_diabetes.csv` | Regresi (target `target`) | Diabetes dataset, via scikit-learn |
| `clustering_wine.csv` | Clustering | Wine dataset tanpa kolom label, via scikit-learn |
| `uji_missing_kategorik.csv` | Uji data dengan missing value dan kolom kategorik | Turunan dataset diabetes |

## Anggota dan pembagian tugas

| Nama | NIM | Tugas |
| --- | --- | --- |
| Khoirunnisa Dian Purnamasari | 24031030004 | Data Analyst |
| Muhammad Fathurahman Zaki | 24031030016 | Machine Learning Analyst |
| Fatima Nur Qory' Aina | 24031030021 | UI/UX Designer |
| M. Fatih Annabil | 24031030032 | Machine Learning Developer |
| Adika Rafif | 24031030045 | Project Leader & Software Engineer |

## Teknologi

Python, Streamlit, scikit-learn, pandas, NumPy, Plotly. Deploy: Streamlit Community Cloud.
