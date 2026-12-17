<p align="center">
  <img src="assets/logo.png" alt="Logo ML Explorer" width="160">
</p>

<h1 align="center">ML Explorer</h1>

<p align="center">
  Analisis machine learning dari file CSV, tanpa menulis kode.
</p>

Aplikasi web berbasis Streamlit untuk **klasifikasi**, **regresi**, dan **clustering**.
Unggah data, pilih fitur dan algoritma, atur parameter, lalu lihat dan unduh hasilnya.

- **Aplikasi online:** https://nama-app.streamlit.app
- **Tujuan:** tugas Project-Based Learning, Machine Learning Model Deployment


# ML Explorer

> TODO: ganti nama aplikasi, isi link deploy, dan lengkapi data anggota.

Aplikasi web untuk analisis **Supervised Learning** (klasifikasi dan regresi) dan
**Unsupervised Learning** (clustering) tanpa menulis kode. Pengguna mengunggah CSV,
memilih fitur dan algoritma, mengatur parameter, lalu melihat dan mengunduh hasilnya.

- Aplikasi online: `TODO: https://<nama-app>.streamlit.app`
- Dibuat untuk tugas Project-Based Learning: Machine Learning Model Deployment.

## Fitur

| Halaman | Isi |
| --- | --- |
| Home | Nama, deskripsi, anggota kelompok, navigasi |
| Upload Data | Upload CSV, preview, jumlah observasi/variabel, missing values, statistik |
| Supervised Learning | Pilih target & fitur, jenis tugas, algoritma, parameter, proporsi uji; metrik dan visualisasi |
| Unsupervised Learning | Pilih fitur, algoritma, parameter; keanggotaan cluster, PCA 2D, profil cluster, metrik |
| Results | Ringkasan hasil terakhir dan unduh CSV |

## Algoritma

| Jenis | Algoritma | Metrik |
| --- | --- | --- |
| Klasifikasi | SVM (SVC) | Accuracy, precision, recall, F1 (macro), confusion matrix |
| Regresi | Regresi Polinomial, SVM (SVR) | MAE, RMSE, R² |
| Clustering | Mean Shift, DBSCAN | Silhouette, Davies-Bouldin, Calinski-Harabasz |

## Batasan input

CSV, maksimal 5 MB, 5.000 baris, dan 30 fitur (+1 kolom target).

## Cara menjalankan di komputer

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Cara memakai

1. Buka **Upload Data**, unggah CSV atau pilih dataset contoh di folder `data/`.
2. Buka **Supervised Learning** atau **Unsupervised Learning**, atur pilihan di panel kiri, klik **Jalankan**.
3. Lihat hasil di panel kanan, lalu unduh CSV di tab hasil atau di halaman **Results**.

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

Python, Streamlit, scikit-learn, pandas, Plotly. Deploy: Streamlit Community Cloud.
