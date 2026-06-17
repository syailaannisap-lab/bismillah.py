import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Identifikasi Aldehid dan Keton",
    page_icon="🧪",
    layout="wide"
)

# ================= CSS =================
st.markdown(""" <style> .stApp{ background: linear-gradient(135deg,#0f172a,#1e293b); } section[data-testid="stSidebar"]{ background:#111827; } section[data-testid="stSidebar"] *{ color:white; } .hero{ background:linear-gradient(90deg,#2563eb,#7c3aed); padding:40px; border-radius:25px; text-align:center; color:white; margin-bottom:20px; } .card{ background:white; padding:20px; border-radius:18px; box-shadow:0 4px 15px rgba(0,0,0,0.2); margin-bottom:15px; } .footer{ text-align:center; color:white; padding:20px; } </style> """, unsafe_allow_html=True)

# ================= MENU =================
menu = st.sidebar.radio(
    "📌 Pilih Menu",
    [
        "🏠 Beranda",
        "📚 Teori Dasar",
        "⚛️ Struktur Molekul",
        "⚗️ Sifat Fisika & Kimia",
        "🧪 Uji Identifikasi",
        "🧬 Hemiasetal & Asetal",
        "🏭 Aplikasi",
        "🔬 Praktikum Virtual",
        "💡 Fakta Menarik",
        "🎯 Kesimpulan",
        "📚 Referensi"
    ]
)

# ================= BERANDA =================
if menu == "🏠 Beranda":

    if menu == "🏠 Beranda":

st.markdown("""
<div class="hero">
    <h1>🧪 IDENTIFIKASI ALDEHID DAN KETON</h1>
    <h3>Media Pembelajaran Interaktif Kimia Organik</h3>
    <br>
    <p><b>Disusun Oleh Kelompok 6</b></p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">
    <h3>👥 Anggota Kelompok 6</h3>

    1. Arrobbia Ainnur Kalam (2560582)<br>
    2. Rafi Nanda Satria (2560740)<br>
    3. Syaila Annisa Putri (2560791)<br>
    4. Syifa Mawardini (2560793)<br>
    5. Yusela Tsalsa Siwi (2560808)
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Aldehid", "-CHO")
c2.metric("Keton", ">C=O")
c3.metric("Pereaksi", "4")
c4.metric("Topik", "Lengkap")

st.info("""
💡 Website ini membahas struktur, sifat fisika dan kimia,
identifikasi, hemiasetal, asetal, aplikasi aldehid dan keton,
serta praktikum virtual yang interaktif.
""")

st.markdown("""
<div class="card">
    <h3>🎯 Tujuan Pembelajaran</h3>
    <ul>
        <li>Membedakan aldehid dan keton berdasarkan struktur dan sifatnya.</li>
        <li>Memahami prinsip identifikasi senyawa aldehid dan keton.</li>
        <li>Menjelaskan hasil positif dan negatif pada berbagai pengujian.</li>
        <li>Memahami pembentukan hemiasetal dan asetal.</li>
        <li>Menjelaskan aplikasi aldehid dan keton dalam kehidupan sehari-hari dan industri.</li>
    </ul>
</div>
""", unsafe_allow_html=True)
# ================= TEORI =================
elif menu == "📚 Teori Dasar":

    t1,t2,t3 = st.tabs(["Aldehid","Keton","Perbandingan"])

    with t1:
        st.subheader("Aldehid")
        st.latex(r"R-CHO")
        st.write(""" Aldehid adalah senyawa organik yang memiliki gugus karbonil (C=O) di ujung rantai karbon. Contoh: formaldehida dan benzaldehida. """)

    with t2:
        st.subheader("Keton")
        st.latex(r"R-CO-R")
        st.write(""" Keton adalah senyawa organik yang memiliki gugus karbonil (C=O) di tengah rantai karbon. Contoh: aseton. """)

    with t3:
        st.table(pd.DataFrame({
            "Aldehid":[
                "Karbonil di ujung rantai",
                "Mudah teroksidasi",
                "Positif Tollens",
                "Positif Fehling"
            ],
            "Keton":[
                "Karbonil di tengah rantai",
                "Sulit teroksidasi",
                "Negatif Tollens",
                "Negatif Fehling"
            ]
        }))

# ================= STRUKTUR =================
elif menu == "⚛️ Struktur Molekul":

    a,b,c = st.columns(3)

    with a:
        st.subheader("Formaldehida")
        st.code(""" O || H - C - H """)

    with b:
        st.subheader("Benzaldehida")
        st.code(""" C6H5 - CHO """)

    with c:
        st.subheader("Aseton")
        st.code(""" O || CH3-C-CH3 """)

    st.success("Aldehid memiliki gugus -CHO, sedangkan keton memiliki gugus >C=O.")

# ================= SIFAT =================
elif menu == "⚗️ Sifat Fisika & Kimia":

    st.subheader("Sifat Fisika")

    st.markdown(""" - Bersifat polar. - Titik didih relatif tinggi. - Larut dalam air untuk rantai pendek. - Memiliki bau khas. """)

    st.subheader("Sifat Kimia")

    st.markdown(""" ### Oksidasi Aldehid mudah teroksidasi menjadi asam karboksilat. ### Reduksi Aldehid dan keton dapat direduksi menjadi alkohol. ### Adisi Nukleofilik Bereaksi dengan alkohol membentuk hemiasetal dan asetal. """)

# ================= IDENTIFIKASI =================
elif menu == "🧪 Uji Identifikasi":

    uji = st.selectbox(
        "Pilih Pereaksi",
        ["Schiff","Tollens","Fehling","NaHSO₃"]
    )

    if uji == "Schiff":

        st.success(""" HASIL POSITIF ✓ Warna merah muda hingga ungu ✓ Menunjukkan adanya aldehid """)

        st.error(""" HASIL NEGATIF ✗ Tidak ada perubahan warna ✗ Menunjukkan kemungkinan keton """)

    elif uji == "Tollens":

        st.success(""" HASIL POSITIF ✓ Terbentuk cermin perak ✓ Menunjukkan aldehid """)

        st.error(""" HASIL NEGATIF ✗ Tidak terbentuk cermin perak """)

        st.latex(r"RCHO + 2Ag^+ \rightarrow RCOOH + 2Ag")

    elif uji == "Fehling":

        st.success(""" HASIL POSITIF ✓ Endapan merah bata (Cu₂O) """)

        st.error(""" HASIL NEGATIF ✗ Larutan tetap biru """)

        st.latex(r"RCHO + Cu^{2+} \rightarrow Cu_2O")

    else:

        st.success("✓ Terbentuk senyawa adisi bisulfit")
        st.error("✗ Tidak terbentuk adisi")

# ================= HEMIASETAL =================
elif menu == "🧬 Hemiasetal & Asetal":

    t1,t2 = st.tabs(["Hemiasetal","Asetal"])

    with t1:
        st.code("R-CH(OH)-OR")

        st.success(""" ✓ Memiliki gugus OH ✓ Memiliki gugus OR ✓ Terbentuk dari aldehid + 1 alkohol """)

    with t2:
        st.code("R-CH(OR)₂")

        st.success(""" ✓ Memiliki dua gugus OR ✓ Tidak memiliki gugus OH ✓ Terbentuk dari hemiasetal + alkohol berlebih """)

    st.markdown("### Diagram Pembentukan")

    st.code(""" Aldehid + Alkohol ↓ Hemiasetal ↓ + Alkohol Asetal """)

# ================= APLIKASI =================
elif menu == "🏭 Aplikasi":

    c1,c2 = st.columns(2)

    with c1:
        st.markdown(""" <div class="card"> <h3>🧪 Formaldehida</h3> • Pengawet spesimen biologis<br> • Industri resin<br> • Industri tekstil<br> • Industri plastik </div> """, unsafe_allow_html=True)

    with c2:
        st.markdown(""" <div class="card"> <h3>⚗️ Aseton</h3> • Penghapus cat kuku<br> • Pelarut industri<br> • Industri farmasi<br> • Pembersih laboratorium </div> """, unsafe_allow_html=True)

# ================= PRAKTIKUM =================
elif menu == "🔬 Praktikum Virtual":

    sampel = st.selectbox(
        "Pilih Sampel",
        ["Formaldehid","Benzaldehid","Aseton"]
    )

    pereaksi = st.selectbox(
        "Pilih Pereaksi",
        ["Schiff","Tollens","Fehling","NaHSO₃"]
    )

    if st.button("Jalankan Simulasi"):

        if sampel == "Aseton" and pereaksi != "NaHSO₃":
            st.error("NEGATIF")
        else:
            st.balloons()
            st.success("POSITIF")

# ================= FAKTA =================
elif menu == "💡 Fakta Menarik":

    st.info(""" • Formalin mengandung formaldehida. • Aseton adalah keton yang paling banyak digunakan. • Glukosa dapat membentuk hemiasetal siklik. • Banyak parfum mengandung turunan aldehid. """)

# ================= KESIMPULAN =================
elif menu == "🎯 Kesimpulan":

    st.markdown(""" 1. Aldehid dan keton mengandung gugus karbonil. 2. Aldehid lebih mudah teroksidasi dibandingkan keton. 3. Schiff, Tollens, Fehling, dan NaHSO₃ digunakan untuk identifikasi. 4. Hemiasetal dan asetal terbentuk dari reaksi aldehid dengan alkohol. 5. Aldehid dan keton memiliki banyak aplikasi industri. """)

# ================= REFERENSI =================
elif menu == "📚 Referensi":

    st.markdown(""" McMurry, J. Organic Chemistry. Solomons, T.W.G. Organic Chemistry. Modul Praktikum Kimia Organik. """)

st.divider()
st.markdown(
    '<div class="footer">Website Pembelajaran Kimia Organik - Versi Final</div>',
    unsafe_allow_html=True
)
