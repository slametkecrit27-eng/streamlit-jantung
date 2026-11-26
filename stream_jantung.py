import pickle
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="CardioPulse AI | Prediksi Penyakit Jantung",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS: DEEP BLUE & LIGHT BLUE THEME + HEADER & MODERN SIDEBAR ---
st.markdown(
    """
    <style>
    @keyframes fadeSlideUp {
        0% {
            opacity: 0;
            transform: translateY(12px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes pulseBlue {
        0%, 100% {
            box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.45);
        }
        50% {
            box-shadow: 0 0 22px 4px rgba(125, 211, 252, 0.25);
        }
    }

    @keyframes sheenSweep {
        0% {
            left: -120%;
        }
        100% {
            left: 160%;
        }
    }

    /* [PERUBAHAN 1A] Ubah header putih bawaan Streamlit menjadi biru tua & biru muda */
    header[data-testid="stHeader"] {
        background: linear-gradient(90deg, rgba(4, 11, 24, 0.94) 0%, rgba(7, 25, 51, 0.94) 100%) !important;
        border-bottom: 1px solid rgba(125, 211, 252, 0.22) !important;
        backdrop-filter: blur(10px);
    }

    header[data-testid="stHeader"] button,
    header[data-testid="stHeader"] svg {
        color: #7dd3fc !important;
        fill: #7dd3fc !important;
    }

    /* [PERUBAHAN 1B] Gaya topbar informasi di bagian atas halaman */
    .top-navbar {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        background: rgba(8, 26, 54, 0.85);
        border: 1px solid rgba(125, 211, 252, 0.28);
        border-radius: 14px;
        padding: 12px 18px;
        margin-bottom: 14px;
        animation: fadeSlideUp 0.35s ease-out both;
    }

    .top-nav-brand {
        font-size: 0.92rem;
        font-weight: 700;
        color: #ffffff;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .top-nav-meta {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 8px;
        font-size: 0.8rem;
        color: #bae6fd;
    }

    .top-nav-tag {
        background: rgba(56, 189, 248, 0.14);
        border: 1px solid rgba(125, 211, 252, 0.32);
        color: #7dd3fc;
        padding: 3px 10px;
        border-radius: 999px;
        font-weight: 600;
    }

    .stApp {
        background: radial-gradient(circle at 14% 12%, rgba(56, 189, 248, 0.18), transparent 42%),
                    radial-gradient(circle at 86% 18%, rgba(37, 99, 235, 0.22), transparent 48%),
                    linear-gradient(155deg, #040b18 0%, #071933 55%, #051124 100%);
        color: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Sidebar modern biru tua + aksen biru muda */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #071830 0%, #040e1e 100%) !important;
        border-right: 1px solid rgba(125, 211, 252, 0.26) !important;
    }

    section[data-testid="stSidebar"] * {
        color: #f0f9ff;
    }

    .sb-brand-card {
        background: linear-gradient(135deg, rgba(14, 52, 94, 0.72), rgba(7, 24, 48, 0.9));
        border: 1px solid rgba(125, 211, 252, 0.32);
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 14px;
        animation: fadeSlideUp 0.4s ease-out both;
    }

    .sb-brand-title {
        font-size: 1.15rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0 0 6px 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .sb-brand-desc {
        font-size: 0.84rem;
        line-height: 1.45;
        color: #bae6fd;
        margin: 0;
    }

    .sb-section-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #7dd3fc;
        margin: 14px 0 8px 2px;
    }

    .sb-code-card {
        background: rgba(9, 29, 58, 0.82);
        border: 1px solid rgba(125, 211, 252, 0.2);
        border-radius: 14px;
        padding: 10px 12px;
        animation: fadeSlideUp 0.5s ease-out both;
    }

    .sb-code-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 7px 6px;
        border-bottom: 1px solid rgba(125, 211, 252, 0.12);
        font-size: 0.86rem;
    }

    .sb-code-row:last-child {
        border-bottom: none;
    }

    .sb-feat-name {
        color: #e0f2fe;
        font-weight: 600;
    }

    .sb-val-chip {
        background: rgba(56, 189, 248, 0.16);
        border: 1px solid rgba(125, 211, 252, 0.35);
        color: #7dd3fc;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 2px 9px;
        border-radius: 999px;
    }

    .sb-meta-box {
        margin-top: 12px;
        background: rgba(14, 52, 94, 0.42);
        border: 1px solid rgba(125, 211, 252, 0.24);
        border-radius: 12px;
        padding: 11px 13px;
        font-size: 0.8rem;
        color: #bae6fd;
    }

    label, div[data-testid="stNumberInput"] label, div[data-testid="stSelectbox"] label {
        color: #e0f2fe !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }

    div[data-testid="stNumberInput"] > div > div {
        background-color: #091d3a !important;
        border: 1px solid rgba(125, 211, 252, 0.4) !important;
        border-radius: 10px !important;
        overflow: hidden;
    }

    div[data-testid="stNumberInput"] input,
    div[data-testid="stNumberInput"] input::placeholder {
        background-color: #091d3a !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        opacity: 1 !important;
        font-weight: 700 !important;
        border: none !important;
    }

    div[data-testid="stNumberInput"] button {
        background-color: #0e2a52 !important;
        color: #7dd3fc !important;
        border: none !important;
        border-left: 1px solid rgba(125, 211, 252, 0.25) !important;
        border-radius: 0 !important;
        transition: background-color 0.2s ease, color 0.2s ease;
    }

    div[data-testid="stNumberInput"] button:hover {
        background-color: #163d75 !important;
        color: #ffffff !important;
    }

    div[data-testid="stSelectbox"] > div > div {
        background-color: #091d3a !important;
        border: 1px solid rgba(125, 211, 252, 0.4) !important;
        border-radius: 10px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stSelectbox"] > div > div:hover {
        border-color: #38bdf8 !important;
    }

    div[data-testid="stSelectbox"] [data-baseweb="select"],
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] [data-baseweb="select"] span,
    div[data-testid="stSelectbox"] [data-baseweb="select"] div,
    div[data-testid="stSelectbox"] input {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        opacity: 1 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stSelectbox"] svg {
        fill: #7dd3fc !important;
        color: #7dd3fc !important;
    }

    ul[data-baseweb="menu"] {
        background-color: #091d3a !important;
        border: 1px solid rgba(125, 211, 252, 0.42) !important;
    }

    ul[data-baseweb="menu"] li,
    ul[data-baseweb="menu"] li * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 600 !important;
    }

    ul[data-baseweb="menu"] li:hover {
        background-color: rgba(56, 189, 248, 0.28) !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(7, 22, 46, 0.78) !important;
        border: 1px solid rgba(125, 211, 252, 0.22) !important;
        border-radius: 16px !important;
        padding: 6px 12px 14px 12px !important;
        transition: transform 0.22s ease, border-color 0.22s ease;
        animation: fadeSlideUp 0.45s ease-out both;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(56, 189, 248, 0.48) !important;
    }

    .hero-card {
        background: linear-gradient(135deg, rgba(8, 27, 58, 0.92), rgba(14, 52, 94, 0.78));
        border: 1px solid rgba(125, 211, 252, 0.32);
        border-radius: 18px;
        padding: 24px 28px;
        margin-bottom: 18px;
        animation: fadeSlideUp 0.5s ease-out both;
    }

    .badge-sky {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 5px 12px;
        border-radius: 999px;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #7dd3fc;
        background: rgba(56, 189, 248, 0.15);
        border: 1px solid rgba(125, 211, 252, 0.4);
        margin-bottom: 10px;
    }

    div[data-testid="stMetric"] {
        background: rgba(8, 25, 52, 0.88);
        border: 1px solid rgba(125, 211, 252, 0.28);
        border-radius: 14px;
        padding: 14px 16px;
        transition: transform 0.2s ease, border-color 0.2s ease;
        animation: fadeSlideUp 0.4s ease-out both;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: #38bdf8;
    }

    .stFormSubmitButton > button, .stButton > button {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, #1d4ed8 0%, #0284c7 52%, #38bdf8 100%) !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        border: 1px solid rgba(186, 230, 253, 0.35) !important;
        border-radius: 12px !important;
        padding: 12px 24px !important;
        transition: transform 0.2s ease, box-shadow 0.25s ease, filter 0.2s ease !important;
        animation: pulseBlue 2.8s infinite;
    }

    .stFormSubmitButton > button::after, .stButton > button::after {
        content: "";
        position: absolute;
        top: 0;
        left: -120%;
        width: 65%;
        height: 100%;
        background: linear-gradient(
            120deg,
            transparent,
            rgba(255, 255, 255, 0.32),
            transparent
        );
        transform: skewX(-20deg);
    }

    .stFormSubmitButton > button:hover, .stButton > button:hover {
        transform: translateY(-2px) scale(1.01) !important;
        box-shadow: 0 10px 24px rgba(56, 189, 248, 0.42) !important;
        filter: brightness(1.06);
    }

    .stFormSubmitButton > button:hover::after, .stButton > button:hover::after {
        animation: sheenSweep 0.75s ease forwards;
    }

    .stFormSubmitButton > button:active, .stButton > button:active {
        transform: translateY(1px) scale(0.99) !important;
    }

    .banner-pos {
        background: linear-gradient(135deg, rgba(29, 78, 216, 0.45), rgba(3, 105, 161, 0.35));
        border: 1px solid rgba(125, 211, 252, 0.55);
        border-left: 5px solid #38bdf8;
        border-radius: 16px;
        padding: 20px 22px;
        animation: fadeSlideUp 0.35s ease-out both;
    }

    .banner-neg {
        background: linear-gradient(135deg, rgba(12, 74, 110, 0.55), rgba(15, 23, 42, 0.55));
        border: 1px solid rgba(186, 230, 253, 0.5);
        border-left: 5px solid #7dd3fc;
        border-radius: 16px;
        padding: 20px 22px;
        animation: fadeSlideUp 0.35s ease-out both;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_model(path: str):
    with open(path, "rb") as file:
        return pickle.load(file)


try:
    model = load_model("penyakit_jantung_model.sav")
except FileNotFoundError:
    st.error("File 'penyakit_jantung_model.sav' tidak ditemukan di folder proyek.")
    st.stop()
except Exception as exc:
    st.error(f"Gagal memuat model: {exc}")
    st.stop()

# --- CSS TAMBAHAN: label sejajar & ikon bantuan (?) terlihat di tema gelap ---
st.markdown(
    """
    <style>
    div[data-testid="stWidgetLabel"] {
        min-height: 1.6rem;
    }
    div[data-testid="stWidgetLabel"] p {
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    div[data-testid="stTooltipIcon"] svg,
    [data-testid="stTooltipHoverTarget"] svg {
        color: #7dd3fc !important;
        stroke: #7dd3fc !important;
    }
    .section-desc {
        color: #bae6fd;
        font-size: 0.85rem;
        margin: -6px 0 10px 0;
    }
    .panduan-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.85rem;
    }
    .panduan-table th, .panduan-table td {
        border-bottom: 1px solid rgba(125, 211, 252, 0.15);
        padding: 6px 8px;
        text-align: left;
        color: #e0f2fe;
    }
    .panduan-table th {
        color: #7dd3fc;
    }
    .panduan-table code {
        color: #7dd3fc;
        background: rgba(56, 189, 248, 0.12);
        padding: 1px 6px;
        border-radius: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Urutan kolom HARUS sama dengan dataset saat training (25 fitur)
FEATURE_COLUMNS = [
    "age", "sex", "bmi", "region", "income_level", "smoking_status",
    "alcohol_intake", "physical_activity", "diet_quality", "sleep_hours",
    "stress_level", "diabetes", "hypertension", "family_history",
    "previous_heart_event", "resting_bp", "cholesterol", "fasting_blood_sugar",
    "max_heart_rate", "resting_ecg", "exercise_angina", "st_depression",
    "st_slope", "avg_resting_hr", "hrv_score",
]

# Kiri = nilai asli di dataset (dikirim ke model, JANGAN diubah)
# Kanan = teks Bahasa Indonesia yang tampil di layar
OPSI_KATEGORI = {
    "sex": {"Male": "Laki-laki", "Female": "Perempuan"},
    "region": {
        "Northeast": "Timur Laut",
        "Southeast": "Tenggara",
        "Midwest": "Barat Tengah",
        "Southwest": "Barat Daya",
        "West": "Barat",
    },
    "income_level": {"Low": "Rendah", "Middle": "Menengah", "High": "Tinggi"},
    "smoking_status": {"Never": "Tidak pernah merokok", "Former": "Mantan perokok", "Current": "Perokok aktif"},
    "alcohol_intake": {"Non-drinker": "Tidak minum", "Moderate": "Sedang", "Heavy": "Berat"},
    "physical_activity": {
        "Sedentary": "Jarang bergerak",
        "Light": "Ringan",
        "Active": "Aktif",
        "Very Active": "Sangat aktif",
    },
    "resting_ecg": {
        "Normal": "Normal",
        "ST-T Abnormality": "Kelainan gelombang ST-T",
        "Left Ventricular Hypertrophy": "Penebalan bilik kiri (LVH)",
    },
    "st_slope": {"Upsloping": "Naik", "Flat": "Datar", "Downsloping": "Turun"},
}
YA_TIDAK = {0: "Tidak", 1: "Ya"}

# Penjelasan tiap kolom: (label Indonesia, nama kolom dataset, keterangan)
PANDUAN = {
    "age": ("Usia", "Usia pasien dalam tahun."),
    "sex": ("Jenis Kelamin", "Laki-laki atau perempuan."),
    "bmi": ("Indeks Massa Tubuh", "Berat (kg) dibagi tinggi (m) kuadrat. Normal 18,5 sampai 24,9."),
    "region": ("Wilayah Tempat Tinggal", "Wilayah asal data pasien pada dataset."),
    "income_level": ("Tingkat Pendapatan", "Kelompok pendapatan pasien."),
    "family_history": ("Riwayat Jantung Keluarga", "Ada anggota keluarga yang punya penyakit jantung."),
    "smoking_status": ("Status Merokok", "Kebiasaan merokok pasien."),
    "alcohol_intake": ("Konsumsi Alkohol", "Seberapa sering atau banyak minum alkohol."),
    "physical_activity": ("Aktivitas Fisik", "Tingkat aktivitas fisik sehari-hari."),
    "diet_quality": ("Kualitas Pola Makan", "Skor 1 (sangat buruk) sampai 10 (sangat baik)."),
    "sleep_hours": ("Durasi Tidur", "Rata-rata jam tidur per hari."),
    "stress_level": ("Tingkat Stres", "Skor 1 (sangat rendah) sampai 10 (sangat tinggi)."),
    "diabetes": ("Diabetes", "Pasien menderita diabetes."),
    "hypertension": ("Hipertensi", "Pasien menderita tekanan darah tinggi."),
    "previous_heart_event": ("Riwayat Serangan Jantung", "Pernah mengalami kejadian jantung sebelumnya."),
    "resting_bp": ("Tekanan Darah Istirahat", "Tekanan darah sistolik saat istirahat (mmHg)."),
    "cholesterol": ("Kolesterol Total", "Kadar kolesterol dalam darah (mg/dL)."),
    "fasting_blood_sugar": ("Gula Darah Puasa > 120", "Gula darah puasa di atas 120 mg/dL."),
    "max_heart_rate": ("Detak Jantung Maksimum", "Detak jantung tertinggi saat tes latihan (bpm)."),
    "avg_resting_hr": ("Detak Jantung Istirahat", "Rata-rata detak jantung saat istirahat (bpm)."),
    "hrv_score": ("Skor HRV", "Variabilitas detak jantung, 0 sampai 100. Makin tinggi makin baik."),
    "resting_ecg": ("Hasil EKG Istirahat", "Hasil rekam jantung (EKG) saat istirahat."),
    "exercise_angina": ("Nyeri Dada Saat Olahraga", "Muncul nyeri dada (angina) saat beraktivitas berat."),
    "st_depression": ("Depresi Segmen ST", "Penurunan segmen ST saat latihan dibanding istirahat (mm)."),
    "st_slope": ("Kemiringan Segmen ST", "Bentuk kemiringan segmen ST saat puncak latihan."),
}


def bantuan(kolom):
    label, ket = PANDUAN[kolom]
    return f"{ket}\n\nNama kolom di dataset: `{kolom}`"


def label(kolom, satuan=""):
    teks = PANDUAN[kolom][0]
    return f"{teks} ({satuan})" if satuan else teks


def pilih_kategori(kolom):
    opsi = OPSI_KATEGORI[kolom]
    return st.selectbox(
        label(kolom),
        options=list(opsi.keys()),
        format_func=lambda x: opsi[x],
        index=None,
        placeholder="Pilih...",
        help=bantuan(kolom),
    )


def pilih_ya_tidak(kolom):
    return st.selectbox(
        label(kolom),
        options=[0, 1],
        format_func=lambda x: YA_TIDAK[x],
        index=None,
        placeholder="Pilih...",
        help=bantuan(kolom),
    )


def isi_angka(kolom, satuan, min_v, max_v, step):
    return st.number_input(
        label(kolom, satuan),
        min_value=min_v,
        max_value=max_v,
        value=None,
        step=step,
        placeholder=f"{min_v} - {max_v}",
        help=bantuan(kolom),
    )


def judul_bagian(judul, deskripsi):
    st.markdown(f"#### {judul}")
    st.markdown(f"<p class='section-desc'>{deskripsi}</p>", unsafe_allow_html=True)


with st.sidebar:
    st.markdown(
        """
        <div class="sb-brand-card">
            <div class="sb-brand-title">🫀 CardioPulse AI</div>
            <p class="sb-brand-desc">
                Aplikasi prediksi risiko penyakit jantung berdasarkan 25 data pasien.
                Arahkan kursor ke ikon <b>?</b> di setiap kolom untuk melihat penjelasannya.
            </p>
        </div>
        <div class="sb-section-label">Rentang Nilai Normal Dataset</div>
        <div class="sb-code-card">
            <div class="sb-code-row"><span class="sb-feat-name">Usia</span><span class="sb-val-chip">18 - 80 th</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Indeks Massa Tubuh</span><span class="sb-val-chip">15 - 55</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Pola Makan / Stres</span><span class="sb-val-chip">1 - 10</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Tekanan Darah</span><span class="sb-val-chip">90 - 200</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Kolesterol</span><span class="sb-val-chip">100 - 400</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Detak Jantung Maks</span><span class="sb-val-chip">120 - 202</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Depresi Segmen ST</span><span class="sb-val-chip">0 - 6,2</span></div>
            <div class="sb-code-row"><span class="sb-feat-name">Skor HRV</span><span class="sb-val-chip">0 - 100</span></div>
        </div>
        <div class="sb-meta-box">
            <strong>Model:</strong> penyakit_jantung_model.sav<br/>
            <strong>Algoritma:</strong> Regresi Logistik (Pipeline)<br/>
            <strong>Target:</strong> heart_disease (0 = tidak, 1 = ya)
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="top-navbar">
        <div class="top-nav-brand">
            <span>🫀</span>
            <span>CardioPulse AI Workspace</span>
        </div>
        <div class="top-nav-meta">
            <span class="top-nav-tag">25 Data Pasien</span>
            <span class="top-nav-tag">Target: heart_disease</span>
            <span>Input Manual</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-card">
        <div class="badge-sky">● Prediksi Penyakit Jantung 2026</div>
        <h1 style="margin:0; font-size:2.05rem; font-weight:800; color:#ffffff;">
            Prediksi Penyakit Jantung
        </h1>
        <p style="margin:8px 0 0 0; color:#e0f2fe; font-size:0.96rem;">
            Lengkapi data profil, gaya hidup, riwayat medis, dan hasil pemeriksaan jantung pasien,
            lalu klik tombol prediksi di bagian bawah.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("📖 Panduan Pengisian (penjelasan seluruh kolom)"):
    baris = "".join(
        f"<tr><td>{lbl}</td><td><code>{kol}</code></td><td>{ket}</td></tr>"
        for kol, (lbl, ket) in PANDUAN.items()
    )
    st.markdown(
        f"""
        <table class="panduan-table">
            <tr><th>Kolom</th><th>Nama di Dataset</th><th>Keterangan</th></tr>
            {baris}
        </table>
        """,
        unsafe_allow_html=True,
    )

with st.form("form_prediksi_jantung"):
    with st.container(border=True):
        judul_bagian("1. Profil Pasien", "Data diri dan latar belakang pasien.")
        c1, c2, c3 = st.columns(3)
        with c1:
            age = isi_angka("age", "tahun", 18, 100, 1)
        with c2:
            sex = pilih_kategori("sex")
        with c3:
            bmi = isi_angka("bmi", "kg/m²", 10.0, 60.0, 0.1)
        c4, c5, c6 = st.columns(3)
        with c4:
            region = pilih_kategori("region")
        with c5:
            income_level = pilih_kategori("income_level")
        with c6:
            family_history = pilih_ya_tidak("family_history")

    with st.container(border=True):
        judul_bagian("2. Gaya Hidup", "Kebiasaan sehari-hari yang memengaruhi kesehatan jantung.")
        c7, c8, c9 = st.columns(3)
        with c7:
            smoking_status = pilih_kategori("smoking_status")
        with c8:
            alcohol_intake = pilih_kategori("alcohol_intake")
        with c9:
            physical_activity = pilih_kategori("physical_activity")
        c10, c11, c12 = st.columns(3)
        with c10:
            diet_quality = isi_angka("diet_quality", "1-10", 1, 10, 1)
        with c11:
            sleep_hours = isi_angka("sleep_hours", "jam", 0.0, 24.0, 0.1)
        with c12:
            stress_level = isi_angka("stress_level", "1-10", 1, 10, 1)

    with st.container(border=True):
        judul_bagian("3. Riwayat Medis & Hasil Lab", "Penyakit yang pernah atau sedang diderita serta hasil cek darah.")
        c13, c14, c15 = st.columns(3)
        with c13:
            diabetes = pilih_ya_tidak("diabetes")
        with c14:
            hypertension = pilih_ya_tidak("hypertension")
        with c15:
            previous_heart_event = pilih_ya_tidak("previous_heart_event")
        c16, c17, c18 = st.columns(3)
        with c16:
            resting_bp = isi_angka("resting_bp", "mmHg", 50, 260, 1)
        with c17:
            cholesterol = isi_angka("cholesterol", "mg/dL", 80, 700, 1)
        with c18:
            fasting_blood_sugar = pilih_ya_tidak("fasting_blood_sugar")

    with st.container(border=True):
        judul_bagian("4. Pemeriksaan Jantung", "Hasil pengukuran detak jantung, rekam jantung (EKG), dan tes latihan.")
        c19, c20, c21 = st.columns(3)
        with c19:
            max_heart_rate = isi_angka("max_heart_rate", "bpm", 40, 250, 1)
        with c20:
            avg_resting_hr = isi_angka("avg_resting_hr", "bpm", 30.0, 150.0, 0.1)
        with c21:
            hrv_score = isi_angka("hrv_score", "0-100", 0.0, 100.0, 0.1)
        c22, c23, c24 = st.columns(3)
        with c22:
            resting_ecg = pilih_kategori("resting_ecg")
        with c23:
            exercise_angina = pilih_ya_tidak("exercise_angina")
        with c24:
            st_depression = isi_angka("st_depression", "mm", 0.0, 10.0, 0.1)
        c25, _, _ = st.columns(3)
        with c25:
            st_slope = pilih_kategori("st_slope")

    submitted = st.form_submit_button("Prediksi Penyakit Jantung", width="stretch")

if submitted:
    input_data = {
        "age": age, "sex": sex, "bmi": bmi, "region": region,
        "income_level": income_level, "smoking_status": smoking_status,
        "alcohol_intake": alcohol_intake, "physical_activity": physical_activity,
        "diet_quality": diet_quality, "sleep_hours": sleep_hours,
        "stress_level": stress_level, "diabetes": diabetes,
        "hypertension": hypertension, "family_history": family_history,
        "previous_heart_event": previous_heart_event, "resting_bp": resting_bp,
        "cholesterol": cholesterol, "fasting_blood_sugar": fasting_blood_sugar,
        "max_heart_rate": max_heart_rate, "resting_ecg": resting_ecg,
        "exercise_angina": exercise_angina, "st_depression": st_depression,
        "st_slope": st_slope, "avg_resting_hr": avg_resting_hr, "hrv_score": hrv_score,
    }

    kosong = [PANDUAN[k][0] for k, v in input_data.items() if v is None]
    if kosong:
        st.warning("Masih ada kolom yang belum diisi: " + ", ".join(kosong))
        st.stop()

    # Kirim sebagai DataFrame (BUKAN .to_numpy()) karena Pipeline butuh nama kolom
    input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)

    try:
        pred_class = int(model.predict(input_df)[0])
        st.divider()

        if pred_class == 1:
            st.markdown(
                """
                <div class="banner-pos">
                    <h3 style="margin:0 0 6px 0; color:#ffffff;">Terindikasi Berisiko Penyakit Jantung</h3>
                    <p style="margin:0; color:#f0f9ff; font-size:0.95rem;">
                        Model memprediksi kelas 1 (heart_disease = 1). Disarankan melakukan pemeriksaan lanjutan ke dokter.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="banner-neg">
                    <h3 style="margin:0 0 6px 0; color:#ffffff;">Tidak Terindikasi Penyakit Jantung</h3>
                    <p style="margin:0; color:#f0f9ff; font-size:0.95rem;">
                        Model memprediksi kelas 0 (heart_disease = 0). Tetap jaga pola hidup sehat.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
        m1, m2, m3 = st.columns(3)
        m1.metric("Hasil Prediksi", "Berisiko" if pred_class == 1 else "Tidak Berisiko")
        m2.metric("Tekanan Darah / Kolesterol", f"{resting_bp} / {cholesterol}")
        m3.metric("Detak Jantung Maksimum", f"{max_heart_rate} bpm")

        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(input_df)[0]
            p1, p2 = st.columns(2)
            p1.metric("Peluang Tidak Sakit Jantung", f"{proba[0] * 100:.2f}%")
            p2.metric("Peluang Sakit Jantung", f"{proba[1] * 100:.2f}%")

        with st.expander("Lihat data yang dikirim ke model"):
            tampil = input_df.T.reset_index()
            tampil.columns = ["Nama Kolom", "Nilai"]
            tampil.insert(0, "Kolom", [PANDUAN[k][0] for k in tampil["Nama Kolom"]])
            tampil["Nilai"] = tampil["Nilai"].astype(str)
            st.dataframe(tampil, width="stretch", hide_index=True)

        st.caption("Hasil ini adalah prediksi model machine learning untuk keperluan tugas, bukan diagnosis medis.")

    except Exception as exc:
        st.error(f"Gagal memproses prediksi: {exc}")