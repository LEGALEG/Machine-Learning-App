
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
/* Background */
.stApp {
    background-color: #F5F7F2;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #234E43 !important;
}

/* Panah Sidebar */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapseButton"] *,
[data-testid="stSidebarExpandButton"],
[data-testid="stSidebarExpandButton"] * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

/* Hover Panah */
[data-testid="stSidebarCollapseButton"]:hover *,
[data-testid="stSidebarExpandButton"]:hover * {
    color: #E7C77A !important;
    fill: #E7C77A !important;
    stroke: #E7C77A !important;
}

/* Menu Belum Aktif */
[data-testid="stSidebar"] a {
    color: #F5F7F2 !important;
    background-color: transparent !important;
    border-radius: 10px;
    padding: 10px 12px;
    font-weight: 600;
}

/* Ikon Menu Belum Aktif */
[data-testid="stSidebar"] a:not([aria-current="page"]) * {
    color: #F5F7F2 !important;
}

/* Menu Aktif */
[data-testid="stSidebar"] a[aria-current="page"] {
    background-color: #E7C77A !important;
    color: #234E43 !important;
    font-weight: 700;
}

/* Tulisan dan Ikon Menu Belum Aktif */
[data-testid="stSidebar"] a[aria-current="page"] * {
    color: #234E43 !important;
}

/* Judul Halaman */
h1, h2, h3 {
    color: #263D33;
}

/* Caption */
.stCaption {
    color: #78877D;
}

/* Tombol */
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

/* Tampilan Bold */
div[data-testid="stDataFrame"] {
    border: 2px solid #234E43 !important;
    border-radius: 14px !important;
    overflow: hidden !important;
    background-color: #FFFFFF !important;
}
div[data-testid="stDataFrame"] canvas {
    border-radius: 12px;
}

/* Menu dan Analisis */
[data-testid="stSidebar"] [data-testid="stNavSectionHeader"] {
    color: #F5F7F2 !important;
}

/* Teks Informasi Dataset */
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
