import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.decomposition import PCA
from sklearn.metrics import calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.neighbors import NearestNeighbors

from core.algorithms import ALGORITMA, CLUSTERING, daftar
from core.data import MAKS_FITUR, DataTidakValid, kolom_mirip_id, siapkan_clustering
from core.ui import form_parameter, wajib_ada_data

st.title("Unsupervised Learning")
if not wajib_ada_data():
    st.stop()

df: pd.DataFrame = st.session_state.df
numerik = [c for c in df.select_dtypes(include=np.number).columns
           if c not in kolom_mirip_id(df)]
kiri, kanan = st.columns([1, 2], gap="large")

with kiri:
    with st.container(border=True):
        st.markdown("**1. Fitur**")
        fitur = st.multiselect("Fitur numerik untuk clustering", numerik,
                               default=numerik[:MAKS_FITUR], max_selections=MAKS_FITUR,
                               help="Data di-imputasi (median) lalu distandardisasi sebelum clustering.")
    with st.container(border=True):
        st.markdown("**2. Algoritma & parameter**")
        algo = st.selectbox("Algoritma", daftar(CLUSTERING))
        st.caption(ALGORITMA[algo]["deskripsi"])
        params = form_parameter(algo, "clu")
        if algo == "DBSCAN" and len(fitur) >= 1:
            with st.expander("Bantuan memilih eps (grafik k-distance)"):
                X_tmp = siapkan_clustering(df, fitur)
                k = int(params["min_samples"])
                jarak, _ = NearestNeighbors(n_neighbors=k).fit(X_tmp).kneighbors(X_tmp)
                kd = np.sort(jarak[:, -1])
                fig = px.line(y=kd, labels={"x": "Titik (diurutkan)", "y": f"Jarak ke tetangga ke-{k}"})
                st.plotly_chart(fig, width="stretch")
                st.caption("Pilih eps di sekitar 'siku' grafik, tempat jarak mulai naik tajam.")
    jalan = st.button("Jalankan clustering", type="primary", width="stretch")

if jalan:
    if len(fitur) < 1:
        st.error("Pilih minimal satu fitur numerik.")
        st.stop()
    try:
        X = siapkan_clustering(df, fitur)
    except DataTidakValid as e:
        st.error(str(e))
        st.stop()
    model = ALGORITMA[algo]["buat"](params)
    try:
        with st.spinner("Menjalankan clustering..."):
            label = model.fit_predict(X)
    except Exception as e:  # noqa: BLE001
        st.error(f"Clustering gagal: {e}. Coba ubah parameter.")
        st.stop()

    noise = label == -1
    n_cluster = len(set(label[~noise]))
    metrik = {"Jumlah cluster": n_cluster, "Titik noise": int(noise.sum())}
    if n_cluster >= 2 and (~noise).sum() > n_cluster:
        Xv, lv = X[~noise], label[~noise]
        metrik["Silhouette (↑)"] = silhouette_score(Xv, lv)
        metrik["Davies-Bouldin (↓)"] = davies_bouldin_score(Xv, lv)
        metrik["Calinski-Harabasz (↑)"] = calinski_harabasz_score(Xv, lv)
    if getattr(model, "bandwidth_", None) is not None:
        metrik["Bandwidth dipakai"] = model.bandwidth_

    tabel = df.copy()
    tabel["cluster"] = label
    pca = PCA(n_components=min(2, X.shape[1])).fit(X)
    koord = pca.transform(X)
    st.session_state.hasil_clustering = {
        "algoritma": algo, "parameter": params, "fitur": fitur, "metrik": metrik,
        "tabel": tabel, "pca": koord, "pca_var": pca.explained_variance_ratio_,
    }


with kanan:
    h = st.session_state.hasil_clustering
    if h is None:
        st.info("Pilih fitur dan algoritma di kiri, lalu klik **Jalankan clustering**.")
        st.stop()

    st.markdown(f"**{h['algoritma']}** · {len(h['fitur'])} fitur")

    # Tampilkan metrik
    daftar_metrik = list(h["metrik"].items())
    for i in range(0, len(daftar_metrik), 3):
        baris = daftar_metrik[i:i + 3]
        kolom = st.columns(3)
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

    st.caption(
        "Silhouette, Davies-Bouldin, dan Calinski-Harabasz dihitung tanpa titik noise. "
        "Ketiganya cenderung lebih tinggi untuk cluster berbentuk cembung, jadi kurang adil "
        "untuk metode berbasis kepadatan seperti DBSCAN dan Mean Shift."
    )

    # INTERPRETASI HASIL CLUSTERING 
    with st.expander("Lihat Interpretasi Hasil Clustering", expanded=False):


        metrik = h["metrik"]
        n_cluster = metrik["Jumlah cluster"]
        n_noise = metrik["Titik noise"]
        total_data = len(h["tabel"])
        persen_noise = (n_noise / total_data * 100) if total_data else 0

        if n_cluster < 2:
            st.warning(
                "Cluster yang terbentuk kurang dari dua. "
                "Kualitas pemisahan cluster belum dapat dievaluasi "
                "menggunakan metrik internal. Coba sesuaikan parameter "
                "atau algoritma clustering."
            )
        else:
            st.markdown(
                f"- **Jumlah cluster ({n_cluster})**: "
                f"Data berhasil dikelompokkan menjadi {n_cluster} "
                "cluster berdasarkan kemiripan karakteristik fitur."
            )

            st.markdown(
                f"- **Titik noise ({n_noise})**: "
                f"Terdapat {n_noise} data yang tidak dimasukkan "
                "ke dalam cluster."
            )

            if n_noise > 0:
                st.info(
                    f"Sekitar {persen_noise:.2f}% dari seluruh data "
                    "teridentifikasi sebagai noise atau titik yang "
                    "tidak masuk ke cluster."
                )

            if "Silhouette (↑)" in metrik:
                sil = metrik["Silhouette (↑)"]

                st.markdown(
                    f"- **Silhouette Score ({sil:.4f})**: "
                    "mengukur seberapa dekat suatu data dengan "
                    "cluster-nya dibandingkan cluster lain."
                )

                if sil >= 0.5:
                    st.success(
                        "Silhouette menunjukkan pemisahan cluster "
                        "yang relatif baik."
                    )
                elif sil >= 0.25:
                    st.info(
                        "Silhouette menunjukkan struktur cluster "
                        "yang masih cukup lemah atau sedang."
                    )
                else:
                    st.warning(
                        "Silhouette menunjukkan pemisahan cluster "
                        "yang kurang jelas. Beberapa data mungkin "
                        "berada dekat dengan cluster lain."
                    )

            if "Davies-Bouldin (↓)" in metrik:
                db = metrik["Davies-Bouldin (↓)"]

                st.markdown(
                    f"- **Davies-Bouldin Index ({db:.4f})**: "
                    "mengukur kemiripan antarcluster berdasarkan "
                    "kekompakan dan jarak antarkelompok. "
                    "Nilai yang lebih rendah umumnya lebih baik."
                )

            if "Calinski-Harabasz (↑)" in metrik:
                ch = metrik["Calinski-Harabasz (↑)"]

                st.markdown(
                    f"- **Calinski-Harabasz Index ({ch:.4f})**: "
                    "mengukur perbandingan variasi antarcluster "
                    "dengan variasi di dalam cluster. "
                    "Nilai yang lebih tinggi umumnya lebih baik."
                )

            st.caption(
                "Penilaian metrik merupakan panduan umum. "
                "Davies-Bouldin dan Calinski-Harabasz tidak memiliki "
                "batas universal untuk menentukan clustering baik "
                "atau buruk. Interpretasi juga perlu mempertimbangkan "
                "algoritma dan karakteristik data."
            )

    # TAB HASIL CLUSTERING
    tabel = h["tabel"]
    t_vis, t_profil, t_tabel = st.tabs(
        ["Visualisasi", "Profil cluster", "Keanggotaan"]
    )

    with t_vis:
        lab = tabel["cluster"].astype(str).replace("-1", "noise")

        if h["pca"].shape[1] == 2:
            var = h["pca_var"]
            fig = px.scatter(
                x=h["pca"][:, 0],
                y=h["pca"][:, 1],
                color=lab,
                labels={
                    "x": f"PC1 ({var[0]:.0%})",
                    "y": f"PC2 ({var[1]:.0%})",
                    "color": "Cluster"
                },
                title="Sebaran cluster (proyeksi PCA 2D)",
                opacity=0.75
            )
        else:
            fig = px.strip(
                x=h["pca"][:, 0],
                color=lab,
                title="Sebaran cluster (1 fitur)"
            )

        st.plotly_chart(fig, width="stretch")

        uk = lab.value_counts().rename_axis("Cluster").reset_index(name="Jumlah")
        st.plotly_chart(
            px.bar(uk, x="Cluster", y="Jumlah", title="Ukuran cluster"),
            width="stretch"
        )

    with t_profil:
        st.caption("Rata-rata fitur asli (sebelum standardisasi) per cluster.")
        st.dataframe(
            tabel.groupby("cluster")[h["fitur"]].mean(),
            width="stretch"
        )

    with t_tabel:
        st.dataframe(tabel, width="stretch")
        st.download_button(
            "Unduh hasil clustering (CSV)",
            tabel.to_csv(index=False).encode("utf-8"),
            file_name="hasil_clustering.csv",
            mime="text/csv"
        )

