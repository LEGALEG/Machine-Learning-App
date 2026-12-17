import streamlit as st

st.title("Results")
st.caption("Ringkasan analisis terakhir di sesi ini. Hasil hilang bila halaman di-refresh "
           "atau dataset diganti, karena aplikasi tidak memakai database.")

sup = st.session_state.get("hasil_supervised")
clu = st.session_state.get("hasil_clustering")

if sup is None and clu is None:
    st.info("Belum ada hasil. Jalankan analisis di halaman Supervised atau Unsupervised.")
    st.stop()


def tampilkan_kartu_metrik(metrik_dict: dict, per_baris: int = 3):
    daftar_metrik = list(metrik_dict.items())
    for i in range(0, len(daftar_metrik), per_baris):
        baris = daftar_metrik[i:i + per_baris]
        kolom = st.columns(per_baris)
        for k, (nama, nilai) in zip(kolom, baris):
            teks_nilai = f"{nilai:.4f}" if isinstance(nilai, float) else f"{nilai}"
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


if sup is not None:
    with st.container(border=True):
        st.subheader(f"Supervised: {sup['algoritma']}")
        st.write(f"Tugas **{sup['tugas']}**, target `{sup['target']}`, "
                 f"{len(sup['fitur'])} fitur, {sup['n_latih']} latih / {sup['n_uji']} uji.")
        per_baris_sup = 4 if len(sup["metrik"]) == 4 else 3
        tampilkan_kartu_metrik(sup["metrik"], per_baris=per_baris_sup)
        st.json(sup["parameter"], expanded=False)
        st.dataframe(sup["tabel"].head(50), width="stretch")
        st.download_button("Unduh hasil prediksi (CSV)",
                           sup["tabel"].to_csv(index=False).encode("utf-8"),
                           file_name="hasil_prediksi.csv", mime="text/csv", key="dl-sup")

if clu is not None:
    with st.container(border=True):
        st.subheader(f"Clustering: {clu['algoritma']}")
        tampilkan_kartu_metrik(clu["metrik"], per_baris=3)
        st.json(clu["parameter"], expanded=False)
        st.dataframe(clu["tabel"].head(50), width="stretch")
        st.download_button("Unduh hasil clustering (CSV)",
                           clu["tabel"].to_csv(index=False).encode("utf-8"),
                           file_name="hasil_clustering.csv", mime="text/csv", key="dl-clu")
