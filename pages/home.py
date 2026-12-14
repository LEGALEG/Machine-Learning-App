import pandas as pd
import streamlit as st

from core.algorithms import CLUSTERING, KLASIFIKASI, REGRESI, daftar
from core.config import ANGGOTA, DESKRIPSI_APP, NAMA_APP

st.title(NAMA_APP)
st.write(DESKRIPSI_APP)

st.subheader("Mulai dari sini")
c1, c2, c3, c4 = st.columns(4)
with c1, st.container(border=True):
    st.markdown("**1. Upload Data**")
    st.caption("CSV maks. 5 MB, 5.000 baris, 30 fitur.")
    st.page_link("pages/upload.py", label="Buka", icon=":material/upload:")
with c2, st.container(border=True):
    st.markdown("**2. Supervised**")
    st.caption(", ".join(daftar(KLASIFIKASI) + daftar(REGRESI)))
    st.page_link("pages/supervised.py", label="Buka", icon=":material/model_training:")
with c3, st.container(border=True):
    st.markdown("**3. Unsupervised**")
    st.caption(", ".join(daftar(CLUSTERING)))
    st.page_link("pages/unsupervised.py", label="Buka", icon=":material/scatter_plot:")
with c4, st.container(border=True):
    st.markdown("**4. Results**")
    st.caption("Ringkasan & unduh CSV hasil.")
    st.page_link("pages/results.py", label="Buka", icon=":material/table_view:")

st.subheader("Anggota kelompok")
st.dataframe(pd.DataFrame(ANGGOTA).rename(columns={"nama": "Nama", "nim": "NIM", "peran": "Peran"}),
             hide_index=True, width="stretch")
