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
    kolom = st.columns(len(h["metrik"]))
    for k, (nama, nilai) in zip(kolom, h["metrik"].items()):
        k.metric(nama, f"{nilai:.4f}" if isinstance(nilai, float) else nilai)
    if h["metrik"]["Jumlah cluster"] < 2:
        st.warning("Hanya terbentuk kurang dari 2 cluster, jadi metrik evaluasi tidak bisa dihitung. "
                   "Coba ubah parameter.")
    st.caption("Silhouette, Davies-Bouldin, dan Calinski-Harabasz dihitung tanpa titik noise. "
               "Ketiganya cenderung lebih tinggi untuk cluster berbentuk cembung, jadi kurang adil "
               "untuk metode berbasis kepadatan seperti DBSCAN dan Mean Shift.")

    tabel = h["tabel"]
    t_vis, t_profil, t_tabel = st.tabs(["Visualisasi", "Profil cluster", "Keanggotaan"])
    with t_vis:
        lab = tabel["cluster"].astype(str).replace("-1", "noise")
        if h["pca"].shape[1] == 2:
            var = h["pca_var"]
            fig = px.scatter(x=h["pca"][:, 0], y=h["pca"][:, 1], color=lab,
                             labels={"x": f"PC1 ({var[0]:.0%})", "y": f"PC2 ({var[1]:.0%})",
                                     "color": "Cluster"},
                             title="Sebaran cluster (proyeksi PCA 2D)", opacity=0.75)
        else:
            fig = px.strip(x=h["pca"][:, 0], color=lab, title="Sebaran cluster (1 fitur)")
        st.plotly_chart(fig, width="stretch")
        uk = lab.value_counts().rename_axis("Cluster").reset_index(name="Jumlah")
        st.plotly_chart(px.bar(uk, x="Cluster", y="Jumlah", title="Ukuran cluster"),
                        width="stretch")
    with t_profil:
        st.caption("Rata-rata fitur asli (sebelum standardisasi) per cluster.")
        st.dataframe(tabel.groupby("cluster")[h["fitur"]].mean(), width="stretch")
    with t_tabel:
        st.dataframe(tabel, width="stretch")
        st.download_button("Unduh hasil clustering (CSV)", tabel.to_csv(index=False).encode("utf-8"),
                           file_name="hasil_clustering.csv", mime="text/csv")
