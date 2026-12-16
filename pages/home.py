import html
import re

import streamlit as st

from core.algorithms import KLASIFIKASI, REGRESI, daftar
from core.config import ANGGOTA, DESKRIPSI_APP, NAMA_APP

nama_app = html.escape(str(NAMA_APP))
deskripsi = html.escape(str(DESKRIPSI_APP))


def tampil_html(isi: str) -> None:
    """Render HTML lewat st.markdown tanpa jadi code block.

    Markdown menganggap baris berindentasi 4+ spasi (setelah baris kosong)
    sebagai kode. Jadi indentasi dan baris kosong dibuang dulu, lalu HTML
    dirender sebagai satu blok rapat.
    """
    st.markdown(re.sub(r"\s*\n\s*", " ", isi.strip()), unsafe_allow_html=True)


algoritma_klasifikasi = ", ".join(daftar(KLASIFIKASI))
algoritma_regresi = ", ".join(daftar(REGRESI))

anggota_html = ""

for i, anggota in enumerate(ANGGOTA, start=1):
    nama = html.escape(str(anggota.get("nama", "-")))
    nim = html.escape(str(anggota.get("NIM", "-")))
    nomor = str(i).zfill(2)

    anggota_html += f"""
    <div class="team-card">
        <div class="team-avatar">{nomor}</div>
        <div class="team-info">
            <div class="team-name">{nama}</div>
            <div class="team-nim">NIM {nim}</div>
            <div class="team-role">Tim Pengembang BAHLIL</div>
        </div>
        <div class="team-arrow">↗</div>
    </div>
    """

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.bahlil-home {
    color: #203D33;
    font-family: "Inter", "Segoe UI", sans-serif;
}

.bahlil-home h1,
.bahlil-home h2,
.bahlil-home h3,
.bahlil-home p {
    margin-top: 0;
}

.home-hero {
    position: relative;
    overflow: hidden;
    min-height: 440px;
    padding: 65px 58px;
    border-radius: 26px;
    background:
        radial-gradient(circle at 85% 35%, rgba(91, 190, 157, .28), transparent 28%),
        linear-gradient(115deg, #173D32 0%, #205D4B 58%, #287C67 100%);
    color: #F7F5E9;
    display: flex;
    flex-direction: column;
    justify-content: center;
    margin-bottom: 75px;
}

.hero-label {
    color: #E6C77B;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 24px;
}

.home-hero h1 {
    color: #FFFFFF;
    font-size: clamp(42px, 6vw, 76px);
    font-weight: 800;
    line-height: 1.03;
    letter-spacing: -3px;
    max-width: 690px;
    margin-bottom: 22px;
}

.home-hero p {
    color: #DCECE3;
    font-size: 16px;
    line-height: 1.8;
    max-width: 570px;
}

.hero-orbit {
    position: absolute;
    width: 390px;
    height: 390px;
    right: 4%;
    top: 8%;
    border: 1px solid rgba(235, 239, 210, .22);
    border-radius: 50%;
    animation: orbit 18s linear infinite;
}

.hero-orbit::before,
.hero-orbit::after {
    content: "";
    position: absolute;
    border: 1px solid rgba(235, 239, 210, .22);
    border-radius: 50%;
}

.hero-orbit::before {
    inset: 45px;
}

.hero-orbit::after {
    inset: 95px;
}

.hero-orbit-dot {
    position: absolute;
    width: 13px;
    height: 13px;
    background: #E7C77A;
    border-radius: 50%;
    top: 45px;
    left: 70px;
    box-shadow: 0 0 25px #E7C77A;
}

@keyframes orbit {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

.home-section {
    margin: 65px 0;
}

.section-eyebrow {
    color: #39866D;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin-bottom: 14px;
}

.section-heading {
    color: #203D33;
    font-size: clamp(30px, 4vw, 46px);
    line-height: 1.13;
    letter-spacing: -1.5px;
    font-weight: 800;
    max-width: 720px;
    margin-bottom: 18px;
}

.section-description {
    color: #697A70;
    font-size: 15px;
    line-height: 1.9;
    max-width: 720px;
}

.about-panel {
    padding: 42px;
    border-radius: 22px;
    background: #E9EFE7;
    border-left: 5px solid #39866D;
}

.about-panel p {
    color: #52665A;
    font-size: 15px;
    line-height: 1.9;
    margin-bottom: 0;
}

.approach-panel {
    min-height: 320px;
    padding: 32px;
    border-radius: 22px;
    position: relative;
    overflow: hidden;
    margin-bottom: 14px;
}

.approach-supervised {
    background: #DDECE3;
}

.approach-unsupervised {
    background: #F0E8D7;
}

.approach-number {
    color: rgba(32, 61, 51, .20);
    font-size: 66px;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 28px;
}

.approach-panel h3 {
    color: #203D33;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 14px;
}

.approach-panel p {
    color: #5C7064;
    font-size: 14px;
    line-height: 1.8;
}

.approach-tag {
    display: inline-block;
    padding: 8px 12px;
    margin-top: 12px;
    border-radius: 30px;
    background: rgba(255,255,255,.55);
    color: #356B56;
    font-size: 11px;
    font-weight: 700;
}

.data-visual {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: 22px 0;
    height: 32px;
}

.data-visual span {
    display: block;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: #39866D;
    animation: pulse 2s ease-in-out infinite alternate;
}

.data-visual span:nth-child(2n) {
    width: 19px;
    height: 19px;
    background: #D4A84F;
    animation-delay: .4s;
}

.data-visual span:nth-child(3n) {
    animation-delay: .8s;
}

@keyframes pulse {
    from {
        transform: translateY(0);
        opacity: .55;
    }
    to {
        transform: translateY(-8px);
        opacity: 1;
    }
}

.workflow {
    background: #1D493B;
    color: #F7F5E9;
    border-radius: 24px;
    padding: 42px;
    margin: 70px 0;
}

.workflow .section-eyebrow {
    color: #E7C77A;
}

.workflow .section-heading {
    color: #FFFFFF;
}

.workflow-item {
    border-top: 1px solid rgba(255,255,255,.22);
    padding: 23px 0 10px;
    min-height: 145px;
}

.workflow-number {
    color: #E7C77A;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 13px;
}

.workflow-item h3 {
    color: #FFFFFF;
    font-size: 19px;
    font-weight: 750;
    margin-bottom: 9px;
}

.workflow-item p {
    color: #C7D9CE;
    font-size: 13px;
    line-height: 1.7;
}

@supports (animation-timeline: view()) {
    .reveal {
        animation: reveal-up linear both;
        animation-timeline: view();
        animation-range: entry 0% entry 35%;
    }

    @keyframes reveal-up {
        from {
            opacity: 0;
            transform: translateY(35px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
}

div[data-testid="stPageLink"] a {
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.team-section {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 10%, rgba(76, 153, 117, .22), transparent 30%),
        linear-gradient(135deg, #173D32, #205642);
    border-radius: 26px;
    padding: 48px;
    margin-top: 75px;
    color: #F7F5E9;
}

.team-eyebrow {
    color: #E7C77A;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 18px;
}

.team-title {
    color: #FFFFFF;
    font-size: clamp(32px, 4vw, 48px);
    line-height: 1.12;
    letter-spacing: -1.5px;
    font-weight: 800;
    max-width: 600px;
    margin-bottom: 15px;
}

.team-description {
    color: #C7D9CE;
    font-size: 14px;
    line-height: 1.8;
    max-width: 570px;
    margin-bottom: 38px;
}

.team-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
}

.team-card {
    position: relative;
    display: flex;
    align-items: center;
    gap: 16px;
    min-width: 0;
    padding: 20px;
    border: 1px solid rgba(255,255,255,.13);
    border-radius: 17px;
    background: rgba(255,255,255,.075);
    transition: all .3s ease;
}

.team-card:hover {
    background: rgba(255,255,255,.14);
    border-color: rgba(231,199,122,.65);
    transform: translateY(-5px);
}

.team-avatar {
    width: 52px;
    height: 52px;
    min-width: 52px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 15px;
    background: #E5EBD9;
    color: #205642;
    font-size: 19px;
    font-weight: 800;
}

.team-info {
    min-width: 0;
    flex: 1;
}

.team-name {
    color: #FFFFFF;
    font-size: 14px;
    font-weight: 800;
    line-height: 1.5;
    overflow-wrap: anywhere;
}

.team-nim {
    color: #C7D9CE;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: .5px;
    margin-top: 5px;
}

.team-role {
    color: #E7C77A;
    font-size: 10px;
    font-weight: 700;
    margin-top: 7px;
}

.team-arrow {
    color: #E7C77A;
    font-size: 20px;
    margin-left: auto;
    align-self: flex-start;
}

.team-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
    margin-top: 55px;
    padding-top: 25px;
    border-top: 1px solid rgba(255,255,255,.2);
}

.team-brand {
    color: #FFFFFF;
    font-size: 35px;
    font-weight: 850;
    letter-spacing: -2px;
}

.team-tagline {
    color: #E7C77A;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-top: 5px;
}

.team-year {
    color: #C7D9CE;
    font-size: 11px;
    text-align: right;
}

@media (max-width: 768px) {
    .home-hero {
        min-height: 390px;
        padding: 38px 27px;
        border-radius: 19px;
    }

    .home-hero h1 {
        font-size: 43px;
        letter-spacing: -2px;
    }

    .home-hero p {
        font-size: 14px;
    }

    .hero-orbit {
        width: 210px;
        height: 210px;
        right: -75px;
        top: 20px;
        opacity: .55;
    }

    .about-panel,
    .approach-panel,
    .workflow {
        padding: 25px;
    }

    .section-heading {
        font-size: 32px;
    }

    .approach-panel {
        min-height: 280px;
    }

    .team-section {
        padding: 27px 21px;
        border-radius: 20px;
    }

    .team-grid {
        grid-template-columns: 1fr;
        gap: 11px;
    }

    .team-card {
        padding: 16px;
    }

    .team-avatar {
        width: 45px;
        height: 45px;
        min-width: 45px;
        font-size: 16px;
    }

    .team-name {
        font-size: 13px;
    }

    .team-footer {
        align-items: flex-start;
        flex-direction: column;
    }

    .team-year {
        text-align: left;
    }
}

</style>
""", unsafe_allow_html=True)

tampil_html(f"""
<div class="bahlil-home">
    <section class="home-hero">
        <div class="hero-orbit">
            <div class="hero-orbit-dot"></div>
        </div>

        <div class="hero-label">MACHINE LEARNING PLATFORM</div>

        <h1>Temukan Makna<br>di Setiap Data.</h1>

        <p>
            Selamat datang di <b>{nama_app}</b>.
            {deskripsi}
        </p>
    </section>
</div>
""")

st.page_link(
    "pages/upload.py",
    label="Mulai Eksplorasi Data",
    icon=":material/arrow_forward:",
)

tampil_html("""
<div class="bahlil-home home-section reveal">

    <div class="section-eyebrow">01 — Mengenal BAHLIL</div>

    <div class="section-heading">
        Data bukan sekadar angka.
        Di dalamnya ada pola, cerita, dan peluang.
    </div>

    <div class="about-panel">
        <p>
            BAHLIL merupakan platform pembelajaran dan penerapan
            <b>Machine Learning</b> yang dirancang untuk membantu pengguna
            memahami data melalui proses analisis yang lebih terarah.
            Pengguna dapat mengunggah dataset, memilih metode analisis,
            membangun model, serta mengevaluasi hasilnya dalam satu aplikasi.
            <br><br>
            Melalui pendekatan yang interaktif, BAHLIL menghadirkan proses
            analisis data yang lebih mudah dipahami, termasuk bagi pengguna
            yang baru mengenal machine learning.
        </p>
    </div>

</div>
""")

tampil_html("""
<div class="bahlil-home home-section reveal">

    <div class="section-eyebrow">02 — Pendekatan Analisis</div>

    <div class="section-heading">
        Dua pendekatan.<br>Satu tujuan: memahami data.
    </div>

    <p class="section-description">
        Pilih pendekatan machine learning sesuai tujuan analisis
        dan karakteristik dataset yang digunakan.
    </p>

</div>
""")

c1, c2 = st.columns(2, gap="medium")

with c1:
    tampil_html("""
    <div class="bahlil-home approach-panel approach-supervised reveal">

        <div class="approach-number">01</div>

        <div class="data-visual">
            <span></span><span></span><span></span>
            <span></span><span></span><span></span>
        </div>

        <h3>Supervised Learning</h3>

        <p>
            Melatih model menggunakan data yang memiliki label atau
            target untuk memprediksi kategori maupun nilai tertentu.
        </p>

        <div class="approach-tag">Klasifikasi · Regresi</div>

    </div>
    """)

    st.caption(
        "Algoritma tersedia: "
        + html.escape(algoritma_klasifikasi + ", " + algoritma_regresi)
    )

    st.page_link(
        "pages/supervised.py",
        label="Jelajahi Supervised Learning",
        icon=":material/arrow_forward:",
    )

with c2:
    tampil_html("""
    <div class="bahlil-home approach-panel approach-unsupervised reveal">

        <div class="approach-number">02</div>

        <div class="data-visual">
            <span></span><span></span><span></span>
            <span></span><span></span><span></span>
        </div>

        <h3>Unsupervised Learning</h3>

        <p>
            Mengeksplorasi struktur dan pola tersembunyi dalam data
            tanpa memerlukan label atau variabel target.
        </p>

        <div class="approach-tag">Clustering · Eksplorasi Pola</div>

    </div>
    """)

    st.caption("Pendekatan: Clustering dan eksplorasi pola data")

    st.page_link(
        "pages/unsupervised.py",
        label="Jelajahi Unsupervised Learning",
        icon=":material/arrow_forward:",
    )

tampil_html("""
<div class="bahlil-home workflow reveal">

    <div class="section-eyebrow">03 — Cara Kerja</div>

    <div class="section-heading">
        Dari data mentah<br>menjadi insight.
    </div>

    <div class="workflow-item">
        <div class="workflow-number">STEP 01</div>
        <h3>Unggah Data</h3>
        <p>Masukkan dataset yang akan digunakan untuk analisis.</p>
    </div>

    <div class="workflow-item">
        <div class="workflow-number">STEP 02</div>
        <h3>Pilih Algoritma</h3>
        <p>Tentukan pendekatan dan algoritma sesuai kebutuhan.</p>
    </div>

    <div class="workflow-item">
        <div class="workflow-number">STEP 03</div>
        <h3>Jalankan Analisis</h3>
        <p>Proses dataset dan bangun model machine learning.</p>
    </div>

    <div class="workflow-item">
        <div class="workflow-number">STEP 04</div>
        <h3>Temukan Insight</h3>
        <p>Evaluasi hasil model dan pahami informasi yang diperoleh.</p>
    </div>

</div>
""")

st.page_link(
    "pages/upload.py",
    label="Mulai dengan Dataset",
    icon=":material/arrow_forward:",
)

tampil_html("""
<div class="bahlil-home home-section reveal">

    <div class="section-eyebrow">04 — Hasil Analisis</div>

    <div class="section-heading">
        Hasil pemodelan dalam satu tempat.
    </div>

    <p class="section-description">
        Lihat ringkasan proses analisis, evaluasi performa model,
        visualisasi, dan hasil pengolahan data.
    </p>

</div>
""")

st.page_link(
    "pages/results.py",
    label="Lihat Hasil Analisis",
    icon=":material/analytics:",
)

tampil_html(f"""
<div class="bahlil-home team-section reveal">

    <div class="team-eyebrow">05 — DI BALIK BAHLIL</div>

    <div class="team-title">
        Sebuah karya,<br>
        dibangun bersama.
    </div>

    <div class="team-description">
        Platform ini dikembangkan melalui kolaborasi
        sebagai bagian dari proyek pembelajaran Machine Learning.
        Setiap anggota berkontribusi dalam membangun BAHLIL
        sebagai platform eksplorasi dan analisis data.
    </div>

    <div class="team-grid">
        {anggota_html}
    </div>

    <div class="team-footer">

        <div>
            <div class="team-brand">BAHLIL.</div>

            <div class="team-tagline">
                BUILT TO EXPLORE. DESIGNED TO UNDERSTAND.
            </div>
        </div>

        <div class="team-year">
            MACHINE LEARNING PLATFORM<br>
            2026
        </div>

    </div>

</div>
""")
