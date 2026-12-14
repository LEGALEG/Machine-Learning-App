"""Titik masuk aplikasi. Jalankan dengan:  streamlit run app.py"""

import streamlit as st

from core.config import NAMA_APP

st.set_page_config(page_title=NAMA_APP, page_icon=":material/insights:", layout="wide")

# Data dibagi antar halaman lewat session_state.
for kunci in ("df", "nama_file", "hasil_supervised", "hasil_clustering"):
    st.session_state.setdefault(kunci, None)

halaman = st.navigation({
    "Menu": [
        st.Page("pages/home.py", title="Home", icon=":material/home:", default=True),
        st.Page("pages/upload.py", title="Upload Data", icon=":material/upload:"),
    ],
    "Analisis": [
        st.Page("pages/supervised.py", title="Supervised Learning", icon=":material/model_training:"),
        st.Page("pages/unsupervised.py", title="Unsupervised Learning", icon=":material/scatter_plot:"),
        st.Page("pages/results.py", title="Results", icon=":material/table_view:"),
    ],
})

with st.sidebar:
    st.divider()
    if st.session_state.df is not None:
        df = st.session_state.df
        st.caption(f"Dataset aktif: **{st.session_state.nama_file}**  \n"
                   f"{df.shape[0]:,} baris × {df.shape[1]} kolom")
    else:
        st.caption("Belum ada dataset yang diunggah.")

halaman.run()
