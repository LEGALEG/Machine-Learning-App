"""Komponen UI yang dipakai ulang di beberapa halaman."""

from __future__ import annotations

import streamlit as st

from core.algorithms import ALGORITMA


def form_parameter(nama_algo: str, kunci: str) -> dict:
    """Membuat widget parameter otomatis dari definisi di core/algorithms.py."""
    nilai = {}
    for p in ALGORITMA[nama_algo]["parameter"]:
        k = f"{kunci}-{nama_algo}-{p['nama']}"
        bantuan = p.get("bantuan")
        if p["jenis"] == "int":
            nilai[p["nama"]] = st.number_input(
                p["label"], min_value=p["min"], max_value=p["max"],
                value=p["default"], step=p.get("langkah", 1), key=k, help=bantuan)
        elif p["jenis"] == "float":
            nilai[p["nama"]] = st.number_input(
                p["label"], min_value=float(p["min"]), max_value=float(p["max"]),
                value=float(p["default"]), step=float(p.get("langkah", 0.1)),
                key=k, help=bantuan)
        elif p["jenis"] == "pilihan":
            nilai[p["nama"]] = st.selectbox(
                p["label"], p["opsi"], index=p["opsi"].index(p["default"]),
                key=k, help=bantuan)
        elif p["jenis"] == "bool":
            nilai[p["nama"]] = st.checkbox(p["label"], value=p["default"], key=k, help=bantuan)
    return nilai


def wajib_ada_data() -> bool:
    if st.session_state.get("df") is None:
        st.info("Belum ada dataset. Unggah CSV dulu di halaman **Upload Data**.")
        st.page_link("pages/upload.py", label="Ke halaman Upload Data", icon=":material/upload:")
        return False
    return True
