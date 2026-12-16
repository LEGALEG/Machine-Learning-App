import pandas as pd
import streamlit as st

from core.algorithms import CLUSTERING, KLASIFIKASI, REGRESI, daftar
from core.config import ANGGOTA, DESKRIPSI_APP, NAMA_APP

st.markdown(f"""
<div class="hero-box">
    <div class="eyebrow">MACHINE LEARNING PLATFORM</div>
    <h1>{NAMA_APP}</h1>
    <p>{DESKRIPSI_APP}</p>
    <p>
        Explore your data, build intelligent models,
        and discover meaningful insights.
    </p>
</div>
""", unsafe_allow_html=True)

st.subheader("Mulai dari sini")
c1, c2 = st.columns(2)

with c1:
    with st.container(border=True, key="upload-card"):
        st.markdown("### :material/cloud_upload: Upload Data")
        st.write(
            "Unggah dataset CSV dan lihat informasi, "
            "statistik, serta kondisi data."
        )
        st.caption("CSV • Data Preview • Missing Values")
        st.page_link(
            "pages/upload.py",
            label="Mulai Upload",
            icon=":material/upload:"
        )

with c2:
    with st.container(border=True, key="supervised-card"):
        st.markdown("### :material/model_training: Supervised Learning")
        st.write(
            "Bangun model klasifikasi dan regresi "
            "menggunakan algoritma machine learning."
        )
        st.caption(
            "Klasifikasi • Regresi • "
            + ", ".join(daftar(KLASIFIKASI) + daftar(REGRESI))
        )
        st.page_link(
            "pages/supervised.py",
            label="Mulai Analisis",
            icon=":material/model_training:"
        )


# Baris kedua
c3, c4 = st.columns(2)

with c3:
    with st.container(border=True, key="unsupervised-card"):
        st.markdown("### :material/scatter_plot: Unsupervised Learning")
        st.write(
            "Temukan pola dan kelompok tersembunyi "
            "dalam dataset tanpa variabel target."
        )
        st.caption("Clustering • PCA • Cluster Evaluation")
        st.page_link(
            "pages/unsupervised.py",
            label="Mulai Clustering",
            icon=":material/scatter_plot:"
        )

with c4:
    with st.container(border=True, key="results-card"):
        st.markdown("### :material/analytics: Results")
        st.write(
            "Lihat ringkasan hasil analisis dan "
            "unduh hasil pengolahan data."
        )
        st.caption("Model Summary • Evaluation • Download")
        st.page_link(
            "pages/results.py",
            label="Lihat Hasil",
            icon=":material/analytics:"
        )

st.subheader("Anggota kelompok")
st.dataframe(pd.DataFrame(ANGGOTA).rename(columns={"nama": "Nama", "nim": "NIM", "peran": "Peran"}),
             hide_index=True, width="stretch")