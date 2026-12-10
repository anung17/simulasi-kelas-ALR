
import streamlit as st

st.set_page_config(
    page_title="Demografi Indonesia",
    page_icon="🇮🇩",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# CUSTOM CSS
# ==============================

st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-color: #F4F5F0;
    color: #263746;
}

/* HILANGKAN HEADER DEFAULT */
header[data-testid="stHeader"] {
    background-color: transparent;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #263746;
}

[data-testid="stSidebar"] * {
    color: #F4F5F0;
}

/* JUDUL SIDEBAR */
.sidebar-title {
    font-size: 21px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 4px;
}

.sidebar-subtitle {
    font-size: 12px;
    color: #B9C9C0;
    margin-bottom: 30px;
}

/* MENU */
.menu-item {
    padding: 11px 14px;
    margin-bottom: 8px;
    border-radius: 8px;
    color: #E5EBE7;
    font-size: 14px;
}

.menu-active {
    background-color: #829A8B;
    color: white;
    font-weight: 600;
}

/* HERO SECTION */
.hero {
    background-color: #FFFFFF;
    padding: 38px 40px;
    border-radius: 16px;
    border-left: 5px solid #829A8B;
    margin-bottom: 25px;
}

.hero-label {
    color: #829A8B;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.hero-title {
    color: #263746;
    font-size: 34px;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 12px;
}

.hero-desc {
    color: #64736D;
    font-size: 15px;
    line-height: 1.7;
}

/* SECTION TITLE */
.section-title {
    color: #263746;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-desc {
    color: #829087;
    font-size: 13px;
    margin-bottom: 18px;
}

/* INFORMATION CARDS */
.info-card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 13px;
    border: 1px solid #E4E9E4;
    min-height: 155px;
    transition: 0.2s ease;
}

.info-card:hover {
    border-color: #829A8B;
    transform: translateY(-3px);
}

.card-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.card-title {
    color: #263746;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 8px;
}

.card-desc {
    color: #718078;
    font-size: 13px;
    line-height: 1.6;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #829087;
    font-size: 12px;
    padding: 25px 0 10px 0;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR
# ==============================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-title">
        🇮🇩 DEMOGRAFI INDONESIA
    </div>
    <div class="sidebar-subtitle">
        Population Data Analytics
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div class="menu-item menu-active">
        🏠 &nbsp; Halaman Utama
    </div>
    <div class="menu-item">
        👥 &nbsp; Data Kependudukan
    </div>
    <div class="menu-item">
        🗺️ &nbsp; Persebaran Penduduk
    </div>
    <div class="menu-item">
        📊 &nbsp; Struktur Penduduk
    </div>
    <div class="menu-item">
        📈 &nbsp; Analisis Demografi
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("Population Data Analytics & Visualization")


# ==============================
# HERO / OPENING PAGE
# ==============================

st.markdown("""
<div class="hero">

    <div class="hero-label">
        DATA DAN INFORMASI
    </div>

    <div class="hero-title">
        Mengenal Indonesia<br>
        Melalui Data
    </div>

    <div class="hero-desc">
        Visualisasi dan analisis data kependudukan Indonesia
        untuk memahami dinamika, persebaran, dan struktur
        penduduk secara lebih informatif.
    </div>

</div>
""", unsafe_allow_html=True)


# ==============================
# INTRODUCTION
# ==============================

st.markdown("""
<div class="section-title">
    Indonesia dalam Angka
</div>

<div class="section-desc">
    Jelajahi berbagai informasi mengenai kondisi kependudukan Indonesia.
</div>
""", unsafe_allow_html=True)


# ==============================
# INFORMATION CARDS
# ==============================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">👥</div>
        <div class="card-title">Data Kependudukan</div>
        <div class="card-desc">
            Informasi mengenai jumlah dan perkembangan
            penduduk Indonesia dari waktu ke waktu.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">🗺️</div>
        <div class="card-title">Persebaran Penduduk</div>
        <div class="card-desc">
            Gambaran distribusi penduduk berdasarkan
            wilayah dan provinsi di Indonesia.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">📊</div>
        <div class="card-title">Struktur Penduduk</div>
        <div class="card-desc">
            Informasi komposisi penduduk berdasarkan
            usia, jenis kelamin, dan karakteristik lainnya.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# CLOSING INFORMATION
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="hero" style="padding: 25px 30px;">

    <div class="hero-label">
        TENTANG DASHBOARD
    </div>

    <div class="card-title">
        Memahami Dinamika Kependudukan Indonesia
    </div>

    <div class="card-desc">
        Dashboard ini menyajikan informasi kependudukan
        melalui visualisasi data yang sederhana, sistematis,
        dan mudah dipahami.
    </div>

</div>
""", unsafe_allow_html=True)


# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
    DEMOGRAFI INDONESIA<br>
    Population Data Analytics & Visualization
</div>
""", unsafe_allow_html=True)
