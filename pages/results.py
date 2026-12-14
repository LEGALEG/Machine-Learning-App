import pandas as pd
import streamlit as st

st.title("Results")
st.caption("Ringkasan analisis terakhir di sesi ini. Hasil hilang bila halaman di-refresh "
           "atau dataset diganti, karena aplikasi tidak memakai database.")

sup = st.session_state.get("hasil_supervised")
clu = st.session_state.get("hasil_clustering")

if sup is None and clu is None:
    st.info("Belum ada hasil. Jalankan analisis di halaman Supervised atau Unsupervised.")
    st.stop()

if sup is not None:
    with st.container(border=True):
        st.subheader(f"Supervised: {sup['algoritma']}")
        st.write(f"Tugas **{sup['tugas']}**, target `{sup['target']}`, "
                 f"{len(sup['fitur'])} fitur, {sup['n_latih']} latih / {sup['n_uji']} uji.")
        st.dataframe(pd.DataFrame([sup["metrik"]]).round(4), hide_index=True,
                     width="stretch")
        st.json(sup["parameter"], expanded=False)
        st.dataframe(sup["tabel"].head(50), width="stretch")
        st.download_button("Unduh hasil prediksi (CSV)",
                           sup["tabel"].to_csv(index=False).encode("utf-8"),
                           file_name="hasil_prediksi.csv", mime="text/csv", key="dl-sup")

if clu is not None:
    with st.container(border=True):
        st.subheader(f"Clustering: {clu['algoritma']}")
        st.dataframe(pd.DataFrame([clu["metrik"]]).round(4), hide_index=True,
                     width="stretch")
        st.json(clu["parameter"], expanded=False)
        st.dataframe(clu["tabel"].head(50), width="stretch")
        st.download_button("Unduh hasil clustering (CSV)",
                           clu["tabel"].to_csv(index=False).encode("utf-8"),
                           file_name="hasil_clustering.csv", mime="text/csv", key="dl-clu")
