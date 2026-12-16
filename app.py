
"""Titik masuk aplikasi. Jalankan dengan: streamlit run app.py"""

import streamlit as st

from core.config import NAMA_APP

st.set_page_config(
    page_title=NAMA_APP,
    page_icon=":material/insights:",
    layout="wide"
)

# 1. GLOBAL CUSTOM CSS

st.markdown("""
<style>

/* BACKGROUND SELURUH HALAMAN */
.stApp {
    background-color: #F5F7F2;
}

/* SIDEBAR HIJAU TUA */
[data-testid="stSidebar"] {
    background-color: #234E43 !important;
}


/* FONT SIDEBAR */
[data-testid="stSidebar"] {
    font-family: "Inter", "Segoe UI", sans-serif;
}

/* JUDUL KELOMPOK MENU: MENU DAN ANALISIS */
[data-testid="stSidebar"] [data-testid="stSidebarNav"] > div > div > div > span {
    font-size: 12px !important;
    font-weight: 700 !important;
    letter-spacing: 1.2px !important;
    text-transform: uppercase;
    color: #E7C77A !important;
}

/* TULISAN NAVIGASI */
[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
    font-family: "Inter", "Segoe UI", sans-serif !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    letter-spacing: 0.2px;
    border-radius: 12px !important;
}

/* TEKS MENU */
[data-testid="stSidebar"] [data-testid="stSidebarNav"] a span {
    font-weight: 600 !important;
}

/* MENU AKTIF */
[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    font-weight: 750 !important;
}

/* INFORMASI DATASET DI BAGIAN BAWAH */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    font-family: "Inter", "Segoe UI", sans-serif !important;
    font-size: 12px !important;
    line-height: 1.7 !important;
    letter-spacing: 0.1px;
}

/* PANAH SIDEBAR PUTIH */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapseButton"] *,
[data-testid="stSidebarExpandButton"],
[data-testid="stSidebarExpandButton"] * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

/* HOVER PANAH */
[data-testid="stSidebarCollapseButton"]:hover *,
[data-testid="stSidebarExpandButton"]:hover * {
    color: #E7C77A !important;
    fill: #E7C77A !important;
    stroke: #E7C77A !important;
}

/* MENU BELUM AKTIF */
[data-testid="stSidebar"] a {
    color: #F5F7F2 !important;
    background-color: transparent !important;
    border-radius: 10px;
    padding: 10px 12px;
    font-weight: 600;
}

/* IKON MENU BELUM AKTIF */
[data-testid="stSidebar"] a:not([aria-current="page"]) * {
    color: #F5F7F2 !important;
}

/* MENU AKTIF */
[data-testid="stSidebar"] a[aria-current="page"] {
    background-color: #E7C77A !important;
    color: #234E43 !important;
    font-weight: 700;
}

/* TULISAN DAN IKON MENU AKTIF */
[data-testid="stSidebar"] a[aria-current="page"] * {
    color: #234E43 !important;
}

/* JUDUL HALAMAN */
h1, h2, h3 {
    color: #263D33;
}

/* CAPTION */
.stCaption {
    color: #78877D;
}

/* TOMBOL */
.stButton > button,
.stDownloadButton > button {
    background-color: #2A8C82;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #234E43;
    color: white;
}

/* TABEL ANGGOTA KELOMPOK */
div[data-testid="stDataFrame"] {
    border: 2px solid #234E43 !important;
    border-radius: 14px !important;
    overflow: hidden !important;
    background-color: #FFFFFF !important;
}

/* Tampilan area tabel */
div[data-testid="stDataFrame"] canvas {
    border-radius: 12px;
}

/* HEADER HOME */
.hero-box {
    background: linear-gradient(120deg, #234E43, #2A8C82);
    padding: 38px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
}

.hero-box h1 {
    color: white;
    font-size: 38px;
    font-weight: 750;
    margin-bottom: 12px;
}

.hero-box p {
    color: #E4F1E9;
    font-size: 16px;
    line-height: 1.7;
}

.eyebrow {
    color: #E7C77A;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* KARTU MENU HOME */

.st-key-upload-card,
.st-key-upload-card [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #DCEDE7 !important;
    border: 1px solid #C6DED4 !important;
    border-radius: 18px !important;
}

.st-key-supervised-card,
.st-key-supervised-card [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #E4E9F5 !important;
    border: 1px solid #D0D9EC !important;
    border-radius: 18px !important;
}

.st-key-unsupervised-card,
.st-key-unsupervised-card [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #F3EBD9 !important;
    border: 1px solid #E9DDBF !important;
    border-radius: 18px !important;
}

.st-key-results-card,
.st-key-results-card [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #E9E5EF !important;
    border: 1px solid #DCD3E6 !important;
    border-radius: 18px !important;
}

/* JUDUL KELOMPOK MENU DAN ANALISIS */
[data-testid="stSidebar"] [data-testid="stNavSectionHeader"] {
    color: #F5F7F2 !important;
}

/* TEKS INFORMASI DATASET DI SIDEBAR */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #F5F7F2 !important;
}

</style>
""", unsafe_allow_html=True)

# 2. SESSION STATE

for kunci in ("df", "nama_file", "hasil_supervised", "hasil_clustering"):
    st.session_state.setdefault(kunci, None)

# 3. NAVIGASI HALAMAN

halaman = st.navigation({
    "Menu": [
        st.Page("pages/home.py", title="Home", icon=":material/home:", default=True),
        st.Page("pages/upload.py", title="Upload Data", icon=":material/cloud_upload:"),
    ],
    "Analisis": [
        st.Page("pages/supervised.py", title="Supervised Learning", icon=":material/model_training:"),
        st.Page("pages/unsupervised.py", title="Unsupervised Learning", icon=":material/scatter_plot:"),
        st.Page("pages/results.py", title="Results", icon=":material/analytics:"),
    ],
})

# 4. INFORMASI SIDEBAR

with st.sidebar:
    st.divider()

    if st.session_state.df is not None:
        df = st.session_state.df
        st.caption(
            f"Dataset aktif: **{st.session_state.nama_file}**  \n"
            f"{df.shape[0]:,} baris × {df.shape[1]} kolom"
        )
    else:
        st.caption("Belum ada dataset yang diunggah.")

# 5. JALANKAN APLIKASI

halaman.run()
