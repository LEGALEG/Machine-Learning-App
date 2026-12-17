from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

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
    daftar_metrik = [
        ("Observasi", f"{df.shape[0]:,}"),
        ("Variabel", f"{df.shape[1]}"),
        ("Missing values", f"{int(df.isna().sum().sum())}"),
        ("Baris duplikat", f"{int(df.duplicated().sum())}"),
    ]

    kolom = st.columns(4)
    for k, (nama, teks_nilai) in zip(kolom, daftar_metrik):
        k.markdown(
            f"""
            <div style="
                background-color: #FFFFFF;
                border: 1.5px solid #C6DED4;
                border-top: 4px solid #234E43;
                border-radius: 14px;
                padding: 14px 16px;
                margin-bottom: 12px;
                box-shadow: 0 4px 12px rgba(35, 78, 67, 0.08);
            ">
                <div style="
                    color: #5C6F66;
                    font-size: 13px;
                    font-weight: 600;
                    margin-bottom: 6px;
                    line-height: 1.3;
                ">{nama}</div>
                <div style="
                    color: #234E43;
                    font-size: 26px;
                    font-weight: 800;
                    line-height: 1.2;
                ">{teks_nilai}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("**Preview**")
    st.dataframe(df.head(20), width="stretch")
    with st.expander("Info tiap kolom", expanded=True):
        st.dataframe(ringkasan(df), width="stretch")
    with st.expander("Statistik deskriptif"):
        st.dataframe(df.describe(include="all").T, width="stretch")


    
    st.divider()
    st.subheader("Visualisasi Distribusi Data")
    st.caption("Amati pola persebaran data dan identifikasi nilai pencilan pada setiap variabel numerik.")

    kolom_numerik = df.select_dtypes(include="number").columns.tolist()

    if kolom_numerik:
        kolom = st.selectbox(
            "Pilih variabel",
            kolom_numerik
        )

        tab1, tab2 = st.tabs(["Diagram Batang", "Boxplot"])

        with tab1:
            fig = px.histogram(
                df,
                x=kolom,
                nbins=25,
                title=f"Distribusi Frekuensi {kolom}",
                color_discrete_sequence=["#198754"],
                template="plotly_white"
            )

            fig.update_traces(
                marker_line_color="white",
                marker_line_width=1,
                opacity=0.9
            )

            fig.update_layout(
                height=430,
                title=dict(
                    x=0.02,
                    font=dict(size=18, color="#263238")
                ),
                xaxis_title=kolom,
                yaxis_title="Frekuensi",
                font=dict(family="Arial", size=12, color="#455A64"),
                margin=dict(l=50, r=30, t=65, b=50),
                bargap=0.08,
                showlegend=False
            )

            fig.update_xaxes(showgrid=False, zeroline=False)
            fig.update_yaxes(showgrid=True, gridcolor="#EAEAEA", zeroline=False)

            st.plotly_chart(fig, width="stretch")

        with tab2:
            fig = px.box(
                df,
                y=kolom,
                points="outliers",
                orientation="v",
                title=f"Boxplot {kolom}",
                template="plotly_white"
            )

            fig.update_traces(
                fillcolor="rgba(25,135,84,0.25)",
                line=dict(color="#198754", width=2),
                marker=dict(
                    color="#198754",
                    size=2,
                    opacity=0.2
                )
            )

            fig.update_layout(
                height=320,
                title=dict(
                    x=0.02,
                    font=dict(size=18, color="#263238")
                ),
                xaxis_title="",
                yaxis_title=kolom,
                font=dict(family="Arial", size=12, color="#455A64"),
                margin=dict(l=40, r=30, t=65, b=50),
                showlegend=False
            )

            fig.update_xaxes(showgrid=False, showticklabels=False, zeroline=False)
            fig.update_yaxes(showgrid=True, gridcolor="#EAEAEA", zeroline=False)

            st.plotly_chart(fig, width="stretch")

    else:
        st.info("Tidak terdapat variabel numerik.")
