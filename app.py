import streamlit as st
import time

st.set_page_config(page_title="PRPG: 4-Year Update", page_icon="🚗", layout="centered")

# Stylizacja pod ciemny klimat (Andromeda / fiolet / metal)
st.markdown("""
    <style>
    .stApp {
        background-color: #0e0b16;
        color: #e7dfdd;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        border: 1px solid #a239ca;
        background-color: #1c162d;
        color: #e7dfdd;
        font-weight: bold;
        padding: 0.6rem;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #a239ca;
        color: white;
    }
    .box {
        background-color: #1c162d;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #a239ca;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 0
if "score" not in st.session_state:
    st.session_state.score = 0

def next_step(points=0):
    st.session_state.score += points
    st.session_state.step += 1

# EKRAN 0: START
if st.session_state.step == 0:
    st.title("🚗 PRPG: 4-Year Anniversary Patch")
    st.markdown('<div class="box"><b>Wykryto aktualizację relacji:</b><br>Status: <i>Comeback as hell</i><br>Czas trwania znajomości: <b>4 lata</b> (z małym 2-letnim AFK na ogarnięcie lore życiowego).</div>', unsafe_allow_html=True)
    st.write("System wymaga weryfikacji gracza **Monika (ara.2363)** przed odebraniem nagrody rocznicowej.")
    if st.button("🚀 Rozpocznij weryfikację"):
        next_step()
        st.rerun()

# EKRAN 1: PYTANIE O PRPG
elif st.session_state.step == 1:
    st.subheader("Etap 1/4: Wiedza serwerowa")
    st.write("Jaki jest najbardziej optymalny sposób na spędzenie wolnego dnia na PRPG?")
    if st.button("⛏️ Siedzieć 8h na kopce, aż wywali crasha"):
        st.toast("Prawidłowo! 2 tony same się nie wykopią.")
        next_step(1)
        st.rerun()
    if st.button("🚓 Robić pościgi z SAPD (wynik 3:0)"):
        st.toast("Klasa, mustwiny muszą znać swoje miejsce.")
        next_step(1)
        st.rerun()
    if st.button("🍄 Zbierać gziby o 9 rano"):
        st.toast("Nienawidzimy gzibów, ale zaliczam za poświęcenie.")
        next_step(1)
        st.rerun()

# EKRAN 2: KULTURA I MUZYKA
elif st.session_state.step == 2:
    st.subheader("Etap 2/4: Test gustu i kultury")
    st.write("Idziesz na koncert, miało być ostro, a tam jakaś wixa. Co robisz?")
    if st.button("🍺 Ojebuję dwa piwa, wracam do domu i odpalam Celldwellera / Avenged Sevenfold"):
        st.toast("Jedyna słuszna decyzja. Gust 10/10.")
        next_step(1)
        st.rerun()
    if st.button("📞 Dzwonię po Sanepik (jaki sanepik?!)"):
        st.toast("Pięknie, ale następnym razem bez wixy!")
        next_step(1)
        st.rerun()

# EKRAN 3: ANDROMEDA & SUPERNOWA
elif st.session_state.step == 3:
    st.subheader("Etap 3/4: Szybki check dynamiki")
    st.write("Kto tu tak naprawdę ma kontrolę, kiedy Andromeda zaczyna pisać swoje poetyckie teksty?")
    if st.button("👑 Oczywiście, że Pani Menadżer (ja tu rządzę)"):
        st.toast("Niech Ci będzie... na razie 🙂‍↔️")
        next_step(1)
        st.rerun()
    if st.button("🐶 Obie wiemy, kto tu jest 'good girl'"):
        st.toast("Bez komentarza... ><")
        next_step(1)
        st.rerun()

# EKRAN 4: FINAŁ (BEZ PRESJI, NA LUZIE)
elif st.session_state.step == 4:
    st.balloons()
    st.title("🎉 Quest ukończony!")
    st.markdown("""
    <div class="box">
    <b>Podsumowanie 4 lat:</b><br><br>
    Fajnie, że po tym całym rollercoasterze i 2 latach przerwy nasze drogi znowu się zeszły. 
    Dzięki za to, że jesteś <b>moją cichą supernową</b>, za wspólne lawety, pościgi, memy ze Szkolnej i za to, że przy Tobie po prostu dobrze się oddycha.<br><br>
    <i>Zero presji, zero wielkich słów – po prostu fajnie, że jesteś.</i> 💜
    </div>
    """, unsafe_allow_html=True)

    st.write("### Wybierz swój voucher rocznicowy (do odebrania na Discordzie):")
    voucher = st.radio(
        "Wybierz jedną opcję:",
        [
            "🚚 Wspólny konwój lawetami + muzyka z NFS w tle",
            "☕ Wirtualna kawusia (dla mnie) i piwko (dla Ciebie) na VC",
            "💐 Wirtualny bukiet azjatyckich fioletowych lilii + brak marudzenia przez cały dzień"
        ]
    )
    if st.button("🎁 Zatwierdź wybór"):
        st.success(f"Zapisano! Zrób screena i wyślij mi na DC, żebym wiedziała, co mam ogarnąć: **{voucher}**")

    if st.button("🔄 Zagraj jeszcze raz"):
        st.session_state.step = 0
        st.session_state.score = 0
        st.rerun()
