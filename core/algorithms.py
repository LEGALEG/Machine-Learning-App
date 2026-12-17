"""Daftar algoritma yang dipakai aplikasi.

CARA MENGGANTI ALGORITMA
------------------------
Semua algoritma didaftarkan di sini, di dalam kamus ``ALGORITMA``.
Halaman Supervised dan Unsupervised hanya membaca kamus ini, jadi:

1. Mengaktifkan / menonaktifkan algoritma:
   ubah ``"aktif": True`` / ``False`` pada entrinya.
2. Menambah algoritma baru:
   salin satu entri, ganti ``"tugas"``, ``"parameter"``, dan fungsi ``"buat"``.
   Fungsi ``buat`` menerima dict parameter dan mengembalikan objek scikit-learn
   (punya ``fit``/``predict`` atau ``fit_predict``).
   Opsional: ``"cek": fungsi(parameter, n_fitur)`` yang mengembalikan pesan error
   (str) bila kombinasi parameter tidak layak, atau None bila aman.

Tidak perlu mengubah file halaman.

Format satu parameter:
    {"nama": "C", "label": "C (regularisasi)", "jenis": "float",
     "default": 1.0, "min": 0.01, "max": 100.0, "langkah": 0.01,
     "bantuan": "teks penjelasan"}
    jenis yang didukung: "int", "float", "pilihan" (pakai "opsi": [...]), "bool".
"""

from __future__ import annotations

from math import comb

from sklearn.cluster import DBSCAN, KMeans, MeanShift, estimate_bandwidth
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.mixture import GaussianMixture
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.svm import SVC, SVR

KLASIFIKASI = "klasifikasi"
REGRESI = "regresi"
CLUSTERING = "clustering"


# ---------------------------------------------------------------------------
# Fungsi pembuat model
# ---------------------------------------------------------------------------

def _buat_polynomial(p):
    # Data sudah di-scale di tahap preprocessing, jadi fitur polinomial
    # tidak meledak skalanya.
    return make_pipeline(
        PolynomialFeatures(degree=p["degree"], include_bias=False),
        LinearRegression(),
    )


def _cek_polynomial(p, n_fitur):
    """Tolak kombinasi yang menghasilkan terlalu banyak fitur (berat di hosting gratis)."""
    n_baru = comb(n_fitur + p["degree"], p["degree"]) - 1
    if n_baru > 2000:
        return (f"Derajat {p['degree']} dengan {n_fitur} fitur menghasilkan {n_baru:,} fitur "
                "polinomial. Terlalu berat untuk hosting gratis; turunkan derajat atau kurangi fitur.")
    return None


def _buat_svc(p):
    return SVC(C=p["C"], kernel=p["kernel"], gamma=p["gamma"], degree=p["degree"])


def _buat_svr(p):
    return SVR(C=p["C"], kernel=p["kernel"], gamma=p["gamma"],
               epsilon=p["epsilon"], degree=p["degree"])


class _MeanShiftOtomatis:
    """MeanShift dengan opsi bandwidth otomatis (estimate_bandwidth)."""

    def __init__(self, p):
        self.p = p
        self.model_ = None
        self.bandwidth_ = None

    def fit_predict(self, X):
        bw = self.p["bandwidth"]
        if bw <= 0:
            # 0 berarti otomatis. n_samples dibatasi agar cepat (O(n^2)).
            bw = estimate_bandwidth(
                X, quantile=self.p["quantile"],
                n_samples=min(len(X), 1000), random_state=42,
            )
            if bw <= 0:  # data terlalu seragam
                bw = 1.0
        self.bandwidth_ = float(bw)
        self.model_ = MeanShift(bandwidth=bw, bin_seeding=self.p["bin_seeding"])
        try:
            return self.model_.fit_predict(X)
        except ValueError:
            # Pada data berdimensi tinggi, bin seeding bisa tidak menemukan
            # titik di sekitar seed. Ulangi tanpa bin seeding (lebih lambat).
            if not self.p["bin_seeding"]:
                raise
            self.model_ = MeanShift(bandwidth=bw, bin_seeding=False)
            return self.model_.fit_predict(X)


def _buat_meanshift(p):
    return _MeanShiftOtomatis(p)


def _buat_dbscan(p):
    return DBSCAN(eps=p["eps"], min_samples=p["min_samples"])


class _GMMFitPredict:
    def __init__(self, p):
        self.model_ = GaussianMixture(
            n_components=p["n_components"], covariance_type=p["covariance_type"],
            random_state=42,
        )

    def fit_predict(self, X):
        return self.model_.fit(X).predict(X)


# ---------------------------------------------------------------------------
# Parameter yang dipakai bersama
# ---------------------------------------------------------------------------

_P_SVM = [
    {"nama": "C", "label": "C (regularisasi)", "jenis": "float", "default": 1.0,
     "min": 0.01, "max": 100.0, "langkah": 0.01,
     "bantuan": "Makin besar, model makin berusaha memasang data latih (risiko overfit)."},
    {"nama": "kernel", "label": "Kernel", "jenis": "pilihan",
     "opsi": ["Radial Basis Function", "Linear", "Polinomial", "Sigmoid"], "default": "Radial Basis Function",
     "bantuan": "Radial Basis Function dan Polinomial membuat batas keputusan Non-linear."},
    {"nama": "gamma", "label": "Gamma", "jenis": "pilihan",
     "opsi": ["Scale", "Auto"], "default": "Scale",
     "bantuan": "Seberapa jauh pengaruh satu titik data (untuk Radial Basis Function/Polinomial/Sigmoid)."},
    {"nama": "degree", "label": "Derajat (khusus kernel polinomial)", "jenis": "int",
     "default": 3, "min": 2, "max": 5, "langkah": 1, "bantuan": "Diabaikan bila kernel bukan polinomial."},
]


# ---------------------------------------------------------------------------
# DAFTAR ALGORITMA (ubah di sini)
# ---------------------------------------------------------------------------

ALGORITMA = {
    # ---------------- Klasifikasi ----------------
    "SVM (SVC)": {
        "tugas": KLASIFIKASI, "aktif": True,
        "deskripsi": "Support Vector Machine untuk klasifikasi. Mencari batas pemisah "
                     "dengan margin terbesar; kernel membuat batasnya bisa non-linear.",
        "parameter": _P_SVM,
        "buat": _buat_svc,
    },
    "Logistic Regression": {
        "tugas": KLASIFIKASI, "aktif": False,  # cadangan, tinggal set True
        "deskripsi": "Model linear untuk klasifikasi.",
        "parameter": [
            {"nama": "C", "label": "C", "jenis": "float", "default": 1.0,
             "min": 0.01, "max": 100.0, "langkah": 0.01},
        ],
        "buat": lambda p: LogisticRegression(C=p["C"], max_iter=1000),
    },
    "Random Forest (klasifikasi)": {
        "tugas": KLASIFIKASI, "aktif": False,
        "deskripsi": "Kumpulan decision tree.",
        "parameter": [
            {"nama": "n_estimators", "label": "Jumlah pohon", "jenis": "int",
             "default": 200, "min": 10, "max": 500, "langkah": 10},
        ],
        "buat": lambda p: RandomForestClassifier(n_estimators=p["n_estimators"], random_state=42),
    },

    # ---------------- Regresi ----------------
    "Regresi Polinomial": {
        "tugas": REGRESI, "aktif": True,
        "deskripsi": "Regresi non-linear: fitur dipangkatkan dan dikalikan antar-fitur "
                     "(PolynomialFeatures), lalu dipasang regresi linear.",
        "parameter": [
            {"nama": "degree", "label": "Derajat polinomial", "jenis": "int",
             "default": 2, "min": 1, "max": 3, "langkah": 1,
             "bantuan": "Derajat 1 = regresi linear biasa. Derajat tinggi + banyak fitur = "
                        "fitur sangat banyak dan rawan overfit."},
        ],
        "buat": _buat_polynomial,
        "cek": _cek_polynomial,  # opsional: validasi sebelum melatih
    },
    "SVM (SVR)": {
        "tugas": REGRESI, "aktif": True,
        "deskripsi": "Support Vector Regression. Versi regresi dari SVM; galat di dalam "
                     "pita epsilon diabaikan.",
        "parameter": _P_SVM + [
            {"nama": "epsilon", "label": "Epsilon", "jenis": "float", "default": 0.1,
             "min": 0.0, "max": 5.0, "langkah": 0.01,
             "bantuan": "Lebar pita toleransi galat. Catatan: target tidak di-scale."},
        ],
        "buat": _buat_svr,
    },
    "Random Forest (regresi)": {
        "tugas": REGRESI, "aktif": False,
        "deskripsi": "Kumpulan decision tree untuk regresi.",
        "parameter": [
            {"nama": "n_estimators", "label": "Jumlah pohon", "jenis": "int",
             "default": 200, "min": 10, "max": 500, "langkah": 10},
        ],
        "buat": lambda p: RandomForestRegressor(n_estimators=p["n_estimators"], random_state=42),
    },

    # ---------------- Clustering ----------------
    "Mean Shift": {
        "tugas": CLUSTERING, "aktif": True,
        "deskripsi": "Menggeser titik ke arah kepadatan tertinggi (mode). Jumlah cluster "
                     "ditentukan otomatis dari bandwidth.",
        "parameter": [
            {"nama": "bandwidth", "label": "Bandwidth (0 = otomatis)", "jenis": "float",
             "default": 0.0, "min": 0.0, "max": 20.0, "langkah": 0.05,
             "bantuan": "Radius jendela pencarian pada data yang sudah di-scale."},
            {"nama": "quantile", "label": "Quantile (untuk bandwidth otomatis)", "jenis": "float",
             "default": 0.2, "min": 0.05, "max": 0.9, "langkah": 0.05,
             "bantuan": "Makin besar, bandwidth makin besar, cluster makin sedikit."},
            {"nama": "bin_seeding", "label": "Bin seeding (lebih cepat)", "jenis": "bool",
             "default": True},
        ],
        "buat": _buat_meanshift,
    },
    "DBSCAN": {
        "tugas": CLUSTERING, "aktif": True,
        "deskripsi": "Clustering berbasis kepadatan. Titik di area jarang ditandai noise (-1).",
        "parameter": [
            {"nama": "eps", "label": "eps (radius tetangga)", "jenis": "float",
             "default": 0.5, "min": 0.05, "max": 10.0, "langkah": 0.05,
             "bantuan": "Gunakan grafik k-distance untuk memilih nilainya."},
            {"nama": "min_samples", "label": "min_samples", "jenis": "int",
             "default": 5, "min": 2, "max": 50, "langkah": 1},
        ],
        "buat": _buat_dbscan,
    },
    "K-Means": {
        "tugas": CLUSTERING, "aktif": False,
        "deskripsi": "Clustering berbasis centroid.",
        "parameter": [
            {"nama": "n_clusters", "label": "Jumlah cluster", "jenis": "int",
             "default": 3, "min": 2, "max": 15, "langkah": 1},
        ],
        "buat": lambda p: KMeans(n_clusters=p["n_clusters"], n_init=10, random_state=42),
    },
    "Gaussian Mixture": {
        "tugas": CLUSTERING, "aktif": False,
        "deskripsi": "Model campuran Gaussian (EM).",
        "parameter": [
            {"nama": "n_components", "label": "Jumlah komponen", "jenis": "int",
             "default": 3, "min": 2, "max": 15, "langkah": 1},
            {"nama": "covariance_type", "label": "Tipe kovarians", "jenis": "pilihan",
             "opsi": ["full", "tied", "diag", "spherical"], "default": "full"},
        ],
        "buat": lambda p: _GMMFitPredict(p),
    },
}


def daftar(tugas: str) -> list[str]:
    """Nama algoritma aktif untuk satu jenis tugas."""
    return [n for n, a in ALGORITMA.items() if a["tugas"] == tugas and a["aktif"]]
