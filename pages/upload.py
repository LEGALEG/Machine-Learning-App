from pathlib import Path

import pandas as pd
import streamlit as st

from core.data import MAKS_BARIS, MAKS_FITUR, MAKS_MB, DataTidakValid, baca_csv, ringkasan

st.title("Upload Data")
st.caption(f"Format CSV, maks. {MAKS_MB} MB, {MAKS_BARIS:,} baris, {MAKS_FITUR} fitur + 1 target.")

tab_upload, tab_contoh = st.tabs(["Unggah CSV", "Pakai dataset contoh"])

with tab_upload:
    berkas = st.file_uploader("Pilih file CSV", type=["csv"])
    if berkas is not None and berkas.name != st.session_state.get("nama_file"):
        try:
            st.session_state.df = baca_csv(berkas.getvalue(), berkas.name)
            st.session_state.nama_file = berkas.name
            st.session_state.hasil_supervised = None
            st.session_state.hasil_clustering = None
            st.success(f"{berkas.name} berhasil dimuat.")
        except DataTidakValid as e:
            st.error(str(e))

with tab_contoh:
    folder = Path(__file__).resolve().parent.parent / "data"
    contoh = sorted(p.name for p in folder.glob("*.csv"))
    pilih = st.selectbox("Dataset contoh", contoh)
    if st.button("Muat dataset contoh", disabled=not contoh):
        st.session_state.df = baca_csv((folder / pilih).read_bytes(), pilih)
        st.session_state.nama_file = pilih
        st.session_state.hasil_supervised = None
        st.session_state.hasil_clustering = None
        st.success(f"{pilih} dimuat.")

df: pd.DataFrame | None = st.session_state.df
if df is not None:
    st.divider()
    st.subheader(f"Dataset: {st.session_state.nama_file}")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Observasi", f"{df.shape[0]:,}")
    m2.metric("Variabel", df.shape[1])
    m3.metric("Missing values", int(df.isna().sum().sum()))
    m4.metric("Baris duplikat", int(df.duplicated().sum()))

    st.markdown("**Preview**")
    st.dataframe(df.head(20), width="stretch")
    with st.expander("Info tiap kolom", expanded=True):
        st.dataframe(ringkasan(df), width="stretch")
    with st.expander("Statistik deskriptif"):
        st.dataframe(df.describe(include="all").T, width="stretch")
