import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.metrics import (
    accuracy_score, confusion_matrix, f1_score, mean_absolute_error,
    mean_squared_error, precision_score, r2_score, recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from core.algorithms import ALGORITMA, KLASIFIKASI, REGRESI, daftar
from core.data import MAKS_FITUR, buat_preprocessor, kolom_mirip_id, tebak_tugas
from core.ui import form_parameter, wajib_ada_data

st.title("Supervised Learning")
if not wajib_ada_data():
    st.stop()

df: pd.DataFrame = st.session_state.df
kiri, kanan = st.columns([1, 2], gap="large")

# ---------------------------------------------------------------- Pengaturan
with kiri:
    with st.container(border=True):
        st.markdown("**1. Target & fitur**")
        target = st.selectbox("Variabel target", df.columns, index=len(df.columns) - 1)
        saran = tebak_tugas(df[target])
        tugas = st.radio("Jenis tugas", [KLASIFIKASI, REGRESI],
                         index=[KLASIFIKASI, REGRESI].index(saran), horizontal=True,
                         format_func=str.capitalize,
                         help=f"Saran otomatis: {saran}. Regresi untuk target angka kontinu, "
                              "klasifikasi untuk target kategori.")
        calon = [c for c in df.columns if c != target]
        id_cols = kolom_mirip_id(df[calon])
        bawaan = [c for c in calon if c not in id_cols][:MAKS_FITUR]
        fitur = st.multiselect("Fitur", calon, default=bawaan, max_selections=MAKS_FITUR,
                               help="Kolom yang terlihat seperti ID tidak dipilih otomatis.")
        if id_cols:
            st.caption(f"Dilewati karena mirip ID: {', '.join(id_cols)}")

    with st.container(border=True):
        st.markdown("**2. Algoritma & parameter**")
        pilihan = daftar(tugas)
        algo = st.selectbox("Algoritma", pilihan)
        st.caption(ALGORITMA[algo]["deskripsi"])
        params = form_parameter(algo, "sup")

    with st.container(border=True):
        st.markdown("**3. Pembagian data**")
        test_size = st.slider("Proporsi data uji", 0.1, 0.5, 0.2, 0.05)
        seed = st.number_input("Random state", 0, 9999, 42)

    jalan = st.button("Jalankan model", type="primary", width="stretch")

# ---------------------------------------------------------------- Validasi & latih
if jalan:
    data = df[fitur + [target]].dropna(subset=[target])
    y = data[target]
    X = data[fitur]
    pesan = None
    if not fitur:
        pesan = "Pilih minimal satu fitur."
    elif tugas == REGRESI and not pd.api.types.is_numeric_dtype(y):
        pesan = "Target regresi harus numerik."
    elif tugas == KLASIFIKASI and y.nunique() < 2:
        pesan = "Target klasifikasi harus punya minimal 2 kelas."
    elif tugas == KLASIFIKASI and y.nunique() > 50:
        pesan = (f"Target punya {y.nunique()} kelas unik. Disarankan menggunakan regresi karena jumlah kelas terlalu banyak.")
    cek = ALGORITMA[algo].get("cek")
    if pesan is None and cek is not None:
        # Estimasi jumlah fitur setelah one-hot encoding.
        n_fitur = sum(X[c].nunique() if not pd.api.types.is_numeric_dtype(X[c]) else 1
                      for c in fitur)
        pesan = cek(params, n_fitur)
    if pesan:
        st.error(pesan)
        st.stop()

    strat = None
    if tugas == KLASIFIKASI and y.value_counts().min() >= 2:
        strat = y
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=test_size, random_state=int(seed), stratify=strat)

    model = Pipeline([("prep", buat_preprocessor(X_tr)),
                      ("model", ALGORITMA[algo]["buat"](params))])
    try:
        with st.spinner("Melatih model..."):
            model.fit(X_tr, y_tr)
            pred = model.predict(X_te)
    except Exception as e:  # noqa: BLE001
        st.error(f"Model gagal dilatih: {e}")
        st.stop()

    hasil = X_te.copy()
    hasil[f"{target} (aktual)"] = y_te
    hasil[f"{target} (prediksi)"] = pred
    if tugas == KLASIFIKASI:
        metrik = {
            "Accuracy": accuracy_score(y_te, pred),
            "Precision (macro)": precision_score(y_te, pred, average="macro", zero_division=0),
            "Recall (macro)": recall_score(y_te, pred, average="macro", zero_division=0),
            "F1 (macro)": f1_score(y_te, pred, average="macro", zero_division=0),
        }
    else:
        metrik = {
            "MAE": mean_absolute_error(y_te, pred),
            "RMSE": float(np.sqrt(mean_squared_error(y_te, pred))),
            "R²": r2_score(y_te, pred),
        }
    st.session_state.hasil_supervised = {
        "tugas": tugas, "algoritma": algo, "parameter": params, "target": target,
        "fitur": fitur, "n_latih": len(X_tr), "n_uji": len(X_te),
        "metrik": metrik, "tabel": hasil,
    }

# ---------------------------------------------------------------- Hasil
with kanan:
    h = st.session_state.hasil_supervised
    if h is None:
        st.info("Atur pengaturan di kiri, lalu klik **Jalankan model**.")
        st.stop()

    st.markdown(f"**{h['algoritma']}** · {h['tugas']} · target `{h['target']}` · "
                f"{h['n_latih']} data latih, {h['n_uji']} data uji")

    # Tampilkan metrik 2 kolom utk Klasifikasi, 3 utk Regresi
    daftar_metrik = list(h["metrik"].items())
    per_baris = 2 if len(daftar_metrik) == 4 else 3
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

    # Interpretasi Hasil Model 
    with st.expander("Lihat Interpretasi Hasil", expanded=False):


        if h["tugas"] == REGRESI:
            mae = h["metrik"]["MAE"]
            rmse = h["metrik"]["RMSE"]
            r2 = h["metrik"]["R²"]

            st.markdown(
                f"- **MAE ({mae:.4f})**: rata-rata kesalahan "
                f"absolut prediksi sebesar {mae:.4f} satuan target."
            )

            st.markdown(
                f"- **RMSE ({rmse:.4f})**: menunjukkan besarnya "
                f"kesalahan prediksi dengan penalti lebih besar "
                f"untuk kesalahan yang besar."
            )

            st.markdown(
                f"- **R² ({r2:.4f})**: model menjelaskan sekitar "
                f"{r2 * 100:.2f}% variasi nilai target pada data uji."
            )

            if r2 < 0:
                st.warning(
                    "Nilai R² negatif menunjukkan model lebih buruk "
                    "daripada pendekatan sederhana yang selalu "
                    "memprediksi rata-rata target data uji."
                )
            elif r2 < 0.5:
                st.info(
                    "Kemampuan model dalam menjelaskan variasi "
                    "target masih terbatas."
                )
            elif r2 < 0.75:
                st.info(
                    "Model mampu menjelaskan sebagian variasi target, "
                    "tetapi masih terdapat variasi yang belum dijelaskan."
                )
            else:
                st.success(
                    "Model mampu menjelaskan sebagian besar variasi "
                    "target pada data uji."
                )

        else:
            accuracy = h["metrik"]["Accuracy"]
            precision = h["metrik"]["Precision (macro)"]
            recall = h["metrik"]["Recall (macro)"]
            f1 = h["metrik"]["F1 (macro)"]

            st.markdown(
                f"- **Accuracy ({accuracy:.4f})**: "
                f"{accuracy * 100:.2f}% prediksi pada data uji "
                f"berhasil diklasifikasikan dengan benar."
            )

            st.markdown(
                f"- **Precision Macro ({precision:.4f})**: "
                f"rata-rata ketepatan prediksi positif pada setiap kelas."
            )

            st.markdown(
                f"- **Recall Macro ({recall:.4f})**: "
                f"rata-rata kemampuan model mengenali anggota "
                f"dari setiap kelas."
            )

            st.markdown(
                f"- **F1 Macro ({f1:.4f})**: "
                f"rata-rata harmonis antara precision dan recall "
                f"untuk setiap kelas."
            )

            st.info(
                "Metrik macro memberikan bobot yang sama pada setiap "
                "kelas, sehingga kinerja kelas minoritas juga "
                "diperhitungkan."
            )

    t_vis, t_pred = st.tabs(["Visualisasi", "Hasil prediksi"])
    tabel = h["tabel"]
    akt, prd = tabel.columns[-2], tabel.columns[-1]
    with t_vis:
        if h["tugas"] == KLASIFIKASI:
            label = sorted(pd.unique(pd.concat([tabel[akt], tabel[prd]])), key=str)
            cm = confusion_matrix(tabel[akt], tabel[prd], labels=label)
            fig = px.imshow(cm, x=[str(v) for v in label], y=[str(v) for v in label],
                            text_auto=True, color_continuous_scale="Blues",
                            labels={"x": "Prediksi", "y": "Aktual", "color": "Jumlah"},
                            title="Confusion matrix")
            st.plotly_chart(fig, width="stretch")
        else:
            fig = px.scatter(tabel, x=akt, y=prd, title="Aktual vs prediksi", opacity=0.7)
            lo = float(min(tabel[akt].min(), tabel[prd].min()))
            hi = float(max(tabel[akt].max(), tabel[prd].max()))
            fig.add_trace(go.Scatter(x=[lo, hi], y=[lo, hi], mode="lines",
                                     name="Prediksi sempurna", line={"dash": "dash"}))
            st.plotly_chart(fig, width="stretch")
            resid = tabel[akt] - tabel[prd]
            fig2 = px.scatter(x=tabel[prd], y=resid, labels={"x": "Prediksi", "y": "Residual"},
                              title="Residual")
            fig2.add_hline(y=0, line_dash="dash")
            st.plotly_chart(fig2, width="stretch")
    with t_pred:
        st.dataframe(tabel, width="stretch")
        st.download_button("Unduh hasil prediksi (CSV)", tabel.to_csv(index=False).encode("utf-8"),
                           file_name="hasil_prediksi.csv", mime="text/csv")
