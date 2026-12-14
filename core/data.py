"""Validasi upload dan preprocessing."""

from __future__ import annotations

import io

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Batas dari ketentuan dosen. Ubah di sini bila ketentuan berubah.
MAKS_MB = 5
MAKS_BARIS = 5000
MAKS_FITUR = 30          # fitur yang boleh dipakai model
MAKS_KOLOM = MAKS_FITUR + 1  # + 1 kolom target


class DataTidakValid(ValueError):
    pass


def baca_csv(file_bytes: bytes, nama: str) -> pd.DataFrame:
    if not nama.lower().endswith(".csv"):
        raise DataTidakValid("Format file harus CSV.")
    ukuran_mb = len(file_bytes) / (1024 * 1024)
    if ukuran_mb > MAKS_MB:
        raise DataTidakValid(f"Ukuran file {ukuran_mb:.2f} MB melebihi batas {MAKS_MB} MB.")
    try:
        df = pd.read_csv(io.BytesIO(file_bytes))
        if df.shape[1] == 1:
            # Mungkin pemisahnya titik koma (umum pada Excel berbahasa Indonesia).
            df = pd.read_csv(io.BytesIO(file_bytes), sep=";")
    except Exception as e:  # noqa: BLE001
        raise DataTidakValid(f"File tidak bisa dibaca sebagai CSV: {e}") from e
    if df.empty or df.shape[1] < 2:
        raise DataTidakValid("Dataset kosong atau hanya punya satu kolom.")
    if len(df) > MAKS_BARIS:
        raise DataTidakValid(f"Jumlah baris {len(df):,} melebihi batas {MAKS_BARIS:,}.")
    if df.shape[1] > MAKS_KOLOM:
        raise DataTidakValid(
            f"Jumlah kolom {df.shape[1]} melebihi batas {MAKS_KOLOM} "
            f"({MAKS_FITUR} fitur + 1 target)."
        )
    return df


def ringkasan(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "tipe": df.dtypes.astype(str),
        "missing": df.isna().sum(),
        "missing (%)": (df.isna().mean() * 100).round(2),
        "nilai unik": df.nunique(),
    })


def kolom_mirip_id(df: pd.DataFrame) -> list[str]:
    """Kolom yang nilainya unik di tiap baris (kemungkinan ID)."""
    return [c for c in df.columns if df[c].nunique(dropna=True) == len(df)
            and (df[c].dtype == object or pd.api.types.is_integer_dtype(df[c]))]


def tebak_tugas(y: pd.Series) -> str:
    """Saran awal: numerik dengan banyak nilai unik -> regresi."""
    if pd.api.types.is_numeric_dtype(y) and y.nunique() > 15:
        return "regresi"
    return "klasifikasi"


def buat_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Imputasi + scaling untuk numerik, imputasi + one-hot untuk kategorik.

    Dipasang (fit) hanya pada data latih di dalam Pipeline, sehingga tidak ada
    kebocoran informasi dari data uji.
    """
    num = X.select_dtypes(include=np.number).columns.tolist()
    kat = [c for c in X.columns if c not in num]
    return ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), num),
        ("kat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]), kat),
    ], sparse_threshold=0)


def siapkan_clustering(df: pd.DataFrame, fitur: list[str]) -> np.ndarray:
    """Clustering: hanya fitur numerik, imputasi median, lalu standardisasi."""
    X = df[fitur]
    if not all(pd.api.types.is_numeric_dtype(X[c]) for c in fitur):
        raise DataTidakValid("Clustering hanya menerima fitur numerik.")
    X = SimpleImputer(strategy="median").fit_transform(X)
    return StandardScaler().fit_transform(X)
