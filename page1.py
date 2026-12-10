
import streamlit as st

st.set_page_config(
    page_title="Kependudukan Indonesia",
    page_icon="🇮🇩",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# CUSTOM CSS
# ==============================

st.markdown("""
<style>

.stApp {
    background-color: #F3F6FA;
}

[data-testid="stSidebar"] {
    background-color: #10243A;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #10243A, #164E63);
    padding: 45px 40px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    border-bottom: 5px solid #D6AD60;
}

.hero-label {
    color: #D6AD60;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 3px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-top: 15px;
    margin-bottom: 12px;
}

.hero p {
    color: #DCE7EF;
    font-size: 16px;
    line-height: 1.7;
}

.section-title {
    color: #10243A;
    font-size: 22px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border-left: 4px solid #159A9C;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05);
    min-height: 145px;
}

.info-card h4 {
    color: #164E63;
    font-size: 17px;
    margin-bottom: 10px;
}

.info-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.6;
}

.footer {
    text-align: center;
    color: #718096;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR
# ==============================

with st.sidebar:
    st.markdown("## 🇮🇩 DEMOGRAFI ID")
    st.markdown("---")
    st.markdown("### MENU DASHBOARD")
    st.markdown("🏠 Halaman Utama")
    st.markdown("👥 Data Kependudukan")
    st.markdown("📍 Persebaran Penduduk")
    st.markdown("📊 Struktur Penduduk")
    st.markdown("📈 Analisis Demografi")
    st.markdown("---")
    st.caption("Indonesia Population Analytics")


# ==============================
# HERO SECTION
# ==============================

st.markdown("""
<div class="hero">
    <div class="hero-label">INDONESIA • POPULATION ANALYTICS</div>
    <h1>ANALISIS DATA<br>KEPENDUDUKAN INDONESIA</h1>
    <p>
        Eksplorasi dinamika demografi Indonesia melalui analisis
        jumlah penduduk, persebaran wilayah, struktur umur,
        serta perkembangan kependudukan.
    </p>
</div>
""", unsafe_allow_html=True)


# ==============================
# MAIN INDICATORS
# ==============================

st.markdown(
    '<div class="section-title">📌 Indikator Kependudukan</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="👥 Jumlah Penduduk",
        value="Data belum dimuat",
        help="Total penduduk Indonesia"
    )

with col2:
    st.metric(
        label="📍 Persebaran Penduduk",
        value="Data belum dimuat",
        help="Distribusi penduduk antarwilayah"
    )

with col3:
    st.metric(
        label="📈 Pertumbuhan Penduduk",
        value="Data belum dimuat",
        help="Perubahan jumlah penduduk"
    )


# ==============================
# ANALYSIS SECTION
# ==============================

st.markdown(
    '<div class="section-title">🔎 Ruang Lingkup Analisis</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
        <h4>👥 Dinamika Kependudukan</h4>
        <p>
        Menganalisis perubahan jumlah penduduk Indonesia
        dari waktu ke waktu serta faktor yang memengaruhinya.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h4>📍 Persebaran Penduduk</h4>
        <p>
        Mengidentifikasi distribusi penduduk berdasarkan
        wilayah dan ketimpangan persebaran antardaerah.
        </p>
    </div>
    """, unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
        <h4>👨‍👩‍👧 Struktur Penduduk</h4>
        <p>
        Mengkaji komposisi penduduk berdasarkan kelompok
        umur, jenis kelamin, dan karakteristik demografi.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h4>📊 Analisis Demografi</h4>
        <p>
        Menyajikan informasi statistik untuk memahami
        kondisi dan perkembangan kependudukan Indonesia.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# FOOTER
# ==============================

st.markdown("---")

st.markdown("""
<div class="footer">
    <b>ANALISIS DATA KEPENDUDUKAN INDONESIA</b><br>
    Dashboard Statistik dan Visualisasi Demografi Indonesia<br>
    © 2026 | Population Data Analytics
</div>
""", unsafe_allow_html=True)
