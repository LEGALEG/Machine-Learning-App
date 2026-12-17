
import html
import streamlit as st

from core.algorithms import KLASIFIKASI, REGRESI, daftar
from core.config import ANGGOTA, DESKRIPSI_APP, NAMA_APP

nama_app = html.escape(str(NAMA_APP))
deskripsi = html.escape(str(DESKRIPSI_APP))

algoritma_klasifikasi = daftar(KLASIFIKASI)
algoritma_regresi = daftar(REGRESI)
algoritma_clustering = daftar("clustering")


def tampil_html(isi):
    st.html(isi)


def daftar_html(data):
    if not data:
        return "<p class='empty-text'>Belum ada algoritma aktif.</p>"

    return "".join(
        f"<span class='algorithm-chip'>{html.escape(str(item))}</span>"
        for item in data
    )


anggota_html = ""

for i, anggota in enumerate(ANGGOTA, start=1):
    nama = html.escape(str(anggota.get("nama", "-")))
    nim = html.escape(str(anggota.get("NIM", "-")))
    peran = html.escape(str(anggota.get("peran", "-")))  # peran diambil dari core/config.py
    nomor = str(i).zfill(2)

    anggota_html += f"""
    <div class="team-card">
        <div class="team-avatar">{nomor}</div>
        <div class="team-info">
            <div class="team-name">{nama}</div>
            <div class="team-nim">NIM {nim}</div>
            <div class="team-role">{peran}</div>
        </div>
        <div class="team-arrow">↗</div>
    </div>
    """


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --green-dark: #12382D;
    --green-main: #205B47;
    --green-light: #DDECE3;
    --cream: #F5F3E9;
    --gold: #E7C77A;
    --text: #203D33;
    --muted: #718078;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 4rem;
    max-width: 1200px;
}

.bahlil-home {
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

.bahlil-home h1,
.bahlil-home h2,
.bahlil-home h3,
.bahlil-home p {
    font-family: 'DM Sans', sans-serif;
    margin-top: 0;
}

.home-hero {
    position: relative;
    overflow: hidden;
    min-height: 490px;
    padding: 75px 65px;
    border-radius: 30px;
    background:
        radial-gradient(circle at 80% 35%, rgba(104, 192, 151, .25), transparent 28%),
        radial-gradient(circle at 15% 100%, rgba(231, 199, 122, .12), transparent 35%),
        linear-gradient(120deg, #12382D, #205B47 65%, #287B62);
    display: flex;
    flex-direction: column;
    justify-content: center;
    color: white;
    isolation: isolate;
    animation: fadeUp .9s ease both;
}

.hero-content {
    position: relative;
    z-index: 2;
    max-width: 700px;
}

.hero-label,
.section-eyebrow,
.team-eyebrow {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-label {
    color: var(--gold);
    margin-bottom: 25px;
}

.home-hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(46px, 7vw, 82px);
    font-weight: 700;
    letter-spacing: -4px;
    line-height: 1.02;
    color: white;
    margin-bottom: 24px;
}

.hero-highlight {
    color: var(--gold);
}

.home-hero p {
    color: #D9E9DF;
    font-size: 15px;
    line-height: 1.9;
    max-width: 570px;
    margin-bottom: 0;
}

.hero-orbit {
    position: absolute;
    width: 390px;
    height: 390px;
    right: 5%;
    top: 10%;
    border: 1px solid rgba(255,255,255,.19);
    border-radius: 50%;
    animation: orbit 25s linear infinite;
    z-index: 1;
}

.hero-orbit::before,
.hero-orbit::after {
    content: "";
    position: absolute;
    border: 1px solid rgba(255,255,255,.16);
    border-radius: 50%;
}

.hero-orbit::before {
    inset: 48px;
}

.hero-orbit::after {
    inset: 105px;
}

.hero-orbit-dot {
    position: absolute;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: var(--gold);
    top: 55px;
    left: 70px;
    box-shadow: 0 0 25px var(--gold);
}

.hero-small-orbit {
    position: absolute;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #8BD3AC;
    right: 90px;
    bottom: 75px;
    box-shadow: 0 0 20px #8BD3AC;
}

.hero-bottom {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 35px;
    color: #E7C77A;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-line {
    width: 45px;
    height: 1px;
    background: var(--gold);
}

.section-block {
    margin-top: 85px;
    margin-bottom: 35px;
    animation: fadeUp .8s ease both;
}

.section-eyebrow {
    color: #39866D;
    margin-bottom: 15px;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text);
    font-size: clamp(32px, 4.5vw, 49px);
    font-weight: 700;
    line-height: 1.13;
    letter-spacing: -2px;
    max-width: 750px;
    margin-bottom: 18px;
}

.section-description {
    color: var(--muted);
    font-size: 15px;
    line-height: 1.9;
    max-width: 720px;
}

.about-panel {
    padding: 38px 42px;
    border-radius: 22px;
    background: #E9EFE7;
    border-left: 5px solid #39866D;
    transition: transform .3s ease, box-shadow .3s ease;
}

.about-panel:hover {
    transform: translateY(-4px);
    box-shadow: 0 15px 35px rgba(32, 61, 51, .08);
}

.about-panel p {
    color: #52665A;
    font-size: 15px;
    line-height: 2;
    margin: 0;
}

.stat-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 13px;
    margin-top: 20px;
}

.stat-card {
    padding: 22px;
    border: 1px solid #E3EAE2;
    border-radius: 17px;
    background: #FFFFFF;
}

.stat-number {
    color: #205B47;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
}

.stat-label {
    color: #718078;
    font-size: 11px;
    margin-top: 5px;
}

.approach-panel {
    min-height: 320px;
    padding: 30px;
    border-radius: 23px;
    position: relative;
    overflow: hidden;
    transition: transform .35s ease, box-shadow .35s ease;
}

.approach-panel:hover {
    transform: translateY(-8px);
    box-shadow: 0 20px 35px rgba(32, 61, 51, .12);
}

.approach-supervised {
    background: linear-gradient(145deg, #DDECE3, #C8E0D1);
}

.approach-unsupervised {
    background: linear-gradient(145deg, #F3EBD9, #E9DDBF);
}

.approach-number {
    font-family: 'Space Grotesk', sans-serif;
    color: rgba(32, 61, 51, .18);
    font-size: 65px;
    font-weight: 700;
    line-height: 1;
    margin-bottom: 25px;
}

.approach-icon {
    font-size: 30px;
    margin-bottom: 15px;
}

.approach-panel h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #203D33;
    font-size: 25px;
    font-weight: 700;
    margin-bottom: 12px;
}

.approach-panel p {
    color: #5C7064;
    font-size: 14px;
    line-height: 1.85;
}

.approach-tag {
    display: inline-block;
    padding: 8px 13px;
    margin-top: 12px;
    border-radius: 30px;
    background: rgba(255,255,255,.65);
    color: #356B56;
    font-size: 11px;
    font-weight: 700;
}

.algorithm-chip {
    display: inline-block;
    padding: 8px 12px;
    border: 1px solid #DDE8DF;
    border-radius: 30px;
    background: #F6F8F3;
    color: #356B56;
    font-size: 11px;
    font-weight: 700;
    margin: 4px 4px 4px 0;
}

.empty-text {
    color: #718078;
    font-size: 13px;
}

.workflow-panel {
    padding: 42px;
    border-radius: 25px;
    background: #173F32;
    color: white;
    margin-top: 80px;
}

.workflow-panel .section-eyebrow {
    color: var(--gold);
}

.workflow-panel .section-heading {
    color: white;
}

.workflow-step {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    padding: 23px 0;
    border-top: 1px solid rgba(255,255,255,.17);
}

.workflow-number {
    color: var(--gold);
    font-family: 'Space Grotesk', sans-serif;
    font-size: 16px;
    font-weight: 700;
    min-width: 45px;
}

.workflow-step h3 {
    color: white;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 7px;
}

.workflow-step p {
    color: #C7D9CE;
    font-size: 13px;
    line-height: 1.8;
    margin-bottom: 0;
}

.team-section {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 10%, rgba(76, 153, 117, .22), transparent 30%),
        linear-gradient(135deg, #12382D, #205642);
    border-radius: 28px;
    padding: 48px;
    margin-top: 85px;
    color: #F7F5E9;
}

.team-eyebrow {
    color: var(--gold);
    margin-bottom: 18px;
}

.team-title {
    font-family: 'Space Grotesk', sans-serif;
    color: white;
    font-size: clamp(35px, 5vw, 53px);
    line-height: 1.1;
    letter-spacing: -2px;
    font-weight: 700;
    max-width: 600px;
    margin-bottom: 15px;
}

.team-description {
    color: #C7D9CE;
    font-size: 14px;
    line-height: 1.9;
    max-width: 570px;
    margin-bottom: 35px;
}

.team-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 13px;
}

.team-card {
    display: flex;
    align-items: center;
    gap: 15px;
    min-width: 0;
    padding: 19px;
    border: 1px solid rgba(255,255,255,.14);
    border-radius: 17px;
    background: rgba(255,255,255,.07);
    transition: all .3s ease;
}

.team-card:hover {
    transform: translateY(-5px);
    background: rgba(255,255,255,.15);
    border-color: var(--gold);
}

.team-avatar {
    width: 49px;
    height: 49px;
    min-width: 49px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 15px;
    background: #E5EBD9;
    color: #205642;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 700;
}

.team-info {
    flex: 1;
    min-width: 0;
}

.team-name {
    color: white;
    font-size: 13px;
    font-weight: 800;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

.team-nim {
    color: #C7D9CE;
    font-size: 11px;
    margin-top: 5px;
}

.team-role {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    margin-top: 6px;
}

.team-arrow {
    color: var(--gold);
    font-size: 21px;
    transition: transform .3s ease;
}

.team-card:hover .team-arrow {
    transform: translate(4px, -4px);
}

.team-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
    margin-top: 48px;
    padding-top: 25px;
    border-top: 1px solid rgba(255,255,255,.2);
}

.team-brand {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px;
    font-weight: 700;
    letter-spacing: -2px;
}

.team-tagline {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 5px;
}

.team-year {
    color: #C7D9CE;
    font-size: 11px;
    text-align: right;
    line-height: 1.8;
}

div[data-testid="stPageLink"] {
    margin-top: 1.2rem;
    margin-bottom: 1rem;
}

div[data-testid="stPageLink"] a {
    display: inline-flex !important;
    align-items: center !important;
    gap: 10px !important;
    padding: 14px 26px !important;
    border-radius: 14px !important;
    background: linear-gradient(135deg, #205B47, #287B62) !important;
    border: 1.5px solid #39866D !important;
    box-shadow: 0 8px 22px rgba(32, 91, 71, 0.22) !important;
    font-weight: 700 !important;
    transition: all 0.25s ease !important;
    text-decoration: none !important;
}

div[data-testid="stPageLink"] a p,
div[data-testid="stPageLink"] a span {
    color: #FFFFFF !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

div[data-testid="stPageLink"] a:hover {
    transform: translateY(-3px) !important;
    background: linear-gradient(135deg, #12382D, #205B47) !important;
    border-color: #12382D !important;
    box-shadow: 0 12px 26px rgba(18, 56, 45, 0.3) !important;
}

div[data-testid="stPageLink"] a:hover p,
div[data-testid="stPageLink"] a:hover span {
    color: #FFFFFF !important;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px 10px 0 0;
    font-weight: 700;
}

div[data-testid="stExpander"] {
    border-radius: 13px;
    border-color: #E0E9E1;
    background: #FFFFFF;
}

@keyframes orbit {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(22px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 1rem;
    }

    .home-hero {
        min-height: 420px;
        padding: 40px 26px;
        border-radius: 21px;
    }

    .home-hero h1 {
        font-size: 46px;
        letter-spacing: -2.5px;
    }

    .home-hero p {
        font-size: 13px;
    }

    .hero-orbit {
        width: 220px;
        height: 220px;
        right: -85px;
        top: 20px;
        opacity: .5;
    }

    .section-block {
        margin-top: 60px;
    }

    .section-heading {
        font-size: 33px;
        letter-spacing: -1px;
    }

    .about-panel {
        padding: 25px;
    }

    .stat-row {
        grid-template-columns: 1fr;
    }

    .workflow-panel {
        padding: 27px 22px;
    }

    .team-section {
        padding: 29px 21px;
        border-radius: 21px;
    }

    .team-grid {
        grid-template-columns: 1fr;
    }

    .team-card {
        padding: 15px;
    }

    .team-footer {
        flex-direction: column;
        align-items: flex-start;
    }

    .team-year {
        text-align: left;
    }
}

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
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
        <div class="hero-small-orbit"></div>

        <div class="hero-content">
            <div class="hero-label">MACHINE LEARNING PLATFORM</div>

            <h1>
                Temukan Makna<br>
                <span class="hero-highlight">di Setiap Data.</span>
            </h1>

            <p>
                Selamat datang di <b>{nama_app}</b>.
                {deskripsi}
            </p>

            <div class="hero-bottom">
                <span class="hero-line"></span>
                EXPLORE · ANALYZE · UNDERSTAND
            </div>
        </div>
    </section>
</div>
""")

st.page_link(
    "pages/upload.py",
    label="Mulai Eksplorasi Data",
    icon=":material/arrow_forward:",
)


tampil_html("""
<div class="bahlil-home section-block">
    <div class="section-eyebrow">01 — MENGENAL BAHLIL</div>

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
<div class="bahlil-home stat-row">
    <div class="stat-card">
        <div class="stat-number">02</div>
        <div class="stat-label">Pendekatan pembelajaran</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">03</div>
        <div class="stat-label">Jenis tugas analisis</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">∞</div>
        <div class="stat-label">Kemungkinan eksplorasi data</div>
    </div>
</div>
""")

tampil_html("""
<div class="bahlil-home section-block">
    <div class="section-eyebrow">02 — PENDEKATAN ANALISIS</div>

    <div class="section-heading">
        Dua pendekatan.<br>Satu tujuan: memahami data.
    </div>

    <p class="section-description">
        Setiap dataset memiliki karakteristik dan tujuan analisis yang berbeda.
        Kenali pendekatan yang dapat digunakan sebelum membangun model.
    </p>
</div>
""")

c1, c2 = st.columns(2, gap="medium")

with c1:
    tampil_html("""
    <div class="bahlil-home approach-panel approach-supervised">
        <div class="approach-number">01</div>
        <div class="approach-icon">◈</div>
        <h3>Supervised Learning</h3>
        <p>
            Melatih model menggunakan data yang memiliki label atau target
            untuk memprediksi kategori maupun nilai tertentu.
        </p>
        <div class="approach-tag">Klasifikasi · Regresi</div>
    </div>
    """)

    st.page_link(
        "pages/supervised.py",
        label="Jelajahi Supervised Learning",
        icon=":material/arrow_forward:",
    )

with c2:
    tampil_html("""
    <div class="bahlil-home approach-panel approach-unsupervised">
        <div class="approach-number">02</div>
        <div class="approach-icon">✳</div>
        <h3>Unsupervised Learning</h3>
        <p>
            Mengeksplorasi struktur dan pola tersembunyi dalam data
            tanpa memerlukan label atau variabel target.
        </p>
        <div class="approach-tag">Clustering · Eksplorasi Pola</div>
    </div>
    """)

    st.page_link(
        "pages/unsupervised.py",
        label="Jelajahi Unsupervised Learning",
        icon=":material/arrow_forward:",
    )



tab_supervised, tab_unsupervised = st.tabs([
    "Supervised Learning",
    "Unsupervised Learning"
])

if "algoritma_home_aktif" not in st.session_state:
    st.session_state.algoritma_home_aktif = None


def pilih_algoritma(nama):
    if st.session_state.algoritma_home_aktif == nama:
        st.session_state.algoritma_home_aktif = None
    else:
        st.session_state.algoritma_home_aktif = nama


st.markdown("""
<style>
.st-key-home_buka_svc button,
.st-key-home_buka_poly button,
.st-key-home_buka_svr button,
.st-key-home_buka_mean_shift button,
.st-key-home_buka_dbscan button {
    width: auto !important;
    min-height: 34px !important;
    padding: 7px 13px !important;
    border: 1px solid #DDE8DF !important;
    border-radius: 30px !important;
    background: #F6F8F3 !important;
    color: #356B56 !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    box-shadow: none !important;
}

.st-key-home_buka_svc button:hover,
.st-key-home_buka_poly button:hover,
.st-key-home_buka_svr button:hover,
.st-key-home_buka_mean_shift button:hover,
.st-key-home_buka_dbscan button:hover {
    background: #E8F0E9 !important;
    border-color: #356B56 !important;
    color: #356B56 !important;
}
</style>
""", unsafe_allow_html=True)


with tab_supervised:
    st.markdown("#### Algoritma Supervised Learning")
    st.write(
        "BAHLIL menyediakan algoritma untuk dua jenis tugas berikut."
    )

    st.markdown("**Klasifikasi**")

    if st.button(
        "SVM (SVC)  ▾" if st.session_state.algoritma_home_aktif == "svc" else "SVM (SVC)  +",
        key="home_buka_svc",
        on_click=pilih_algoritma,
        args=("svc",)
    ):
        pass

    if st.session_state.algoritma_home_aktif == "svc":
        st.markdown("""
        ### Support Vector Machine (SVC)

        **Pengertian**

        SVM (Support Vector Classification) merupakan algoritma klasifikasi
        yang digunakan untuk memisahkan data ke dalam kelompok atau kelas.

        **Cara Kerja**

        1. Menentukan hyperplane sebagai batas pemisah kelas.
        2. Menentukan margin terbesar.
        3. Mengidentifikasi support vector.
        4. Mengklasifikasikan data baru.
        """)

        st.markdown("**Rumus Hyperplane**")
        st.latex(r"w^T x+b=0")

        st.markdown("""
        **Keterangan**

        - w = vektor bobot.
        - x = vektor fitur.
        - b = bias atau konstanta.

        **Contoh Kasus**

        Mengklasifikasikan mahasiswa berdasarkan jam belajar
        dan nilai ujian menjadi dua kategori.
        """)

    st.markdown("**Regresi**")

    if st.button(
        "Regresi Polinomial  ▾" if st.session_state.algoritma_home_aktif == "poly" else "Regresi Polinomial  +",
        key="home_buka_poly",
        on_click=pilih_algoritma,
        args=("poly",)
    ):
        pass

    if st.session_state.algoritma_home_aktif == "poly":
        st.markdown("""
        ### Regresi Polinomial

        **Pengertian**

        Regresi Polinomial merupakan metode regresi untuk menggambarkan
        hubungan variabel X dan Y yang membentuk pola nonlinier.
        """)

        st.markdown("**Persamaan Model**")
        st.latex(r"\hat{Y}=b_0+b_1X+b_2X^2+\cdots+b_kX^k")

        st.markdown("""
        **Keterangan**

        - Ŷ = nilai prediksi.
        - b₀ = konstanta.
        - b₁, b₂, ..., bₖ = koefisien regresi.
        - X = variabel independen.
        - k = derajat polinomial.

        **Cara Kerja**

        1. Membentuk variabel pangkat X.
        2. Mengestimasi koefisien regresi.
        3. Membentuk kurva prediksi.
        4. Mengevaluasi kesesuaian model.

        **Contoh Kasus**

        Memprediksi nilai ujian mahasiswa berdasarkan jam belajar.
        """)

    if st.button(
        "SVM (SVR)  ▾" if st.session_state.algoritma_home_aktif == "svr" else "SVM (SVR)  +",
        key="home_buka_svr",
        on_click=pilih_algoritma,
        args=("svr",)
    ):
        pass

    if st.session_state.algoritma_home_aktif == "svr":
        st.markdown("""
        ### Support Vector Regression (SVR)

        **Pengertian**

        SVR merupakan pengembangan Support Vector Machine
        yang digunakan untuk memprediksi nilai numerik.

        **Cara Kerja**

        1. Menentukan fungsi regresi.
        2. Membentuk epsilon-tube.
        3. Mengidentifikasi support vector.
        4. Mengoptimalkan kesalahan prediksi.
        """)

        st.markdown("**Persamaan Fungsi Regresi**")
        st.latex(r"f(x)=w^T\phi(x)+b")

        st.markdown("**Fungsi Epsilon-Insensitive Loss**")
        st.latex(r"L_\epsilon(y,f(x))=\max(0,|y-f(x)|-\epsilon)")

        st.markdown("""
        **Keterangan**

        - f(x) = nilai prediksi.
        - φ(x) = transformasi fitur.
        - w = vektor bobot.
        - b = bias.
        - ε = batas toleransi kesalahan.

        **Contoh Kasus**

        Memprediksi penjualan berdasarkan biaya promosi.
        """)


with tab_unsupervised:
    st.markdown("#### Algoritma Unsupervised Learning")
    st.write(
        "Algoritma clustering digunakan untuk menemukan kelompok "
        "atau pola berdasarkan kemiripan karakteristik data."
    )

    st.markdown("**Clustering**")

    if st.button(
        "Mean Shift  ▾" if st.session_state.algoritma_home_aktif == "mean_shift" else "Mean Shift  +",
        key="home_buka_mean_shift",
        on_click=pilih_algoritma,
        args=("mean_shift",)
    ):
        pass

    if st.session_state.algoritma_home_aktif == "mean_shift":
        st.markdown("""
        ### Mean Shift Clustering

        **Pengertian**

        Mean Shift merupakan algoritma clustering berbasis kepadatan
        yang digunakan untuk menemukan pusat kelompok data berdasarkan
        distribusi titik-titik observasi.

        Algoritma ini tidak mengharuskan pengguna menentukan jumlah
        cluster di awal.

        **Cara Kerja**

        1. Menentukan bandwidth sebagai radius pencarian lingkungan data.
        2. Menghitung rata-rata posisi titik dalam lingkungan tersebut.
        3. Menggeser titik menuju rata-rata lokal.
        4. Mengulangi proses hingga mencapai titik konvergensi.
        5. Mengelompokkan titik yang menuju pusat kepadatan yang sama.
        """)

        st.markdown("**Rumus Mean Shift**")
        st.latex(
            r"m(x)=\frac{\sum_{i=1}^{n}K(x_i-x)x_i}"
            r"{\sum_{i=1}^{n}K(x_i-x)}-x"
        )

        st.markdown("""
        **Keterangan**

        - m(x) = vektor Mean Shift.
        - x = posisi titik yang sedang dianalisis.
        - xᵢ = titik observasi ke-i.
        - K = fungsi kernel.
        - n = jumlah observasi.

        **Contoh Kasus**

        Mengelompokkan wilayah berdasarkan karakteristik ekonomi
        tanpa menentukan jumlah kelompok wilayah terlebih dahulu.
        """)

    if st.button(
        "DBSCAN  ▾" if st.session_state.algoritma_home_aktif == "dbscan" else "DBSCAN  +",
        key="home_buka_dbscan",
        on_click=pilih_algoritma,
        args=("dbscan",)
    ):
        pass

    if st.session_state.algoritma_home_aktif == "dbscan":
        st.markdown("""
        ### Density-Based Spatial Clustering of Applications with Noise (DBSCAN)

        **Pengertian**

        DBSCAN merupakan algoritma clustering berbasis kepadatan
        yang mengelompokkan observasi berdasarkan kedekatan dan
        kepadatan titik data.

        DBSCAN dapat mengidentifikasi data pencilan (noise)
        dan tidak mengharuskan pengguna menentukan jumlah cluster di awal.

        **Cara Kerja**

        1. Menentukan nilai Epsilon (ε) sebagai radius lingkungan.
        2. Menentukan MinPts sebagai jumlah minimum titik dalam lingkungan.
        3. Mengidentifikasi core point, border point, dan noise.
        4. Menghubungkan titik-titik yang memenuhi kriteria kepadatan.
        5. Membentuk cluster berdasarkan keterhubungan titik.
        """)

        st.markdown("**Persamaan Lingkungan DBSCAN**")
        st.latex(
            r"N_\epsilon(p)=\{q\in D\mid d(p,q)\leq\epsilon\}"
        )

        st.markdown("""
        **Keterangan**

        - Nε(p) = lingkungan titik p.
        - p = titik observasi yang dianalisis.
        - q = titik observasi lain.
        - d(p,q) = jarak antara titik p dan q.
        - ε = radius maksimum lingkungan.
        - MinPts = jumlah minimum titik untuk membentuk core point.

        **Jenis Titik DBSCAN**

        - Core Point: titik yang memiliki minimal MinPts dalam radius ε.
        - Border Point: titik yang berada dalam lingkungan core point,
          tetapi tidak memenuhi syarat sebagai core point.
        - Noise: titik yang tidak termasuk dalam cluster.

        **Contoh Kasus**

        Mengelompokkan kabupaten/kota berdasarkan kemiripan
        indikator ekonomi dan sosial serta mengidentifikasi
        wilayah yang memiliki karakteristik berbeda.
        """)



tampil_html("""
<div class="bahlil-home workflow-panel">
    <div class="section-eyebrow">03 — CARA KERJA</div>

    <div class="section-heading">
        Dari data mentah<br>menjadi insight.
    </div>

    <div class="workflow-step">
        <div class="workflow-number">01</div>
        <div>
            <h3>Unggah Data</h3>
            <p>Masukkan dataset berformat CSV yang akan digunakan untuk analisis.</p>
        </div>
    </div>

    <div class="workflow-step">
        <div class="workflow-number">02</div>
        <div>
            <h3>Pilih Pendekatan dan Algoritma</h3>
            <p>Tentukan jenis analisis, fitur, target, dan algoritma yang sesuai.</p>
        </div>
    </div>

    <div class="workflow-step">
        <div class="workflow-number">03</div>
        <div>
            <h3>Jalankan Analisis</h3>
            <p>Bangun model dan proses dataset menggunakan parameter yang dipilih.</p>
        </div>
    </div>

    <div class="workflow-step">
        <div class="workflow-number">04</div>
        <div>
            <h3>Evaluasi Hasil</h3>
            <p>Pelajari metrik, visualisasi, dan hasil analisis yang diperoleh.</p>
        </div>
    </div>
</div>
""")

with st.expander("Lihat penjelasan setiap tahapan"):
    st.markdown("""
    - **Unggah Data:** pastikan dataset memiliki struktur kolom yang sesuai.
    - **Pilih Algoritma:** sesuaikan metode dengan tujuan analisis.
    - **Jalankan Analisis:** tentukan parameter dan lakukan pemodelan.
    - **Evaluasi Hasil:** periksa performa model dan interpretasikan hasilnya.
    """)

st.page_link(
    "pages/upload.py",
    label="Mulai dengan Dataset",
    icon=":material/arrow_forward:",
)


tampil_html("""
<div class="bahlil-home section-block">
    <div class="section-eyebrow">04 — HASIL ANALISIS</div>

    <div class="section-heading">
        Hasil pemodelan dalam satu tempat.
    </div>

    <p class="section-description">
        Hasil analisis dapat ditinjau kembali melalui ringkasan performa,
        parameter model, tabel prediksi, dan hasil clustering.
    </p>
</div>
""")

st.page_link(
    "pages/results.py",
    label="Lihat Hasil Analisis",
    icon=":material/analytics:",
)


tampil_html(f"""
<div class="bahlil-home team-section">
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
