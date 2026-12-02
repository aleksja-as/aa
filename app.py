import streamlit as st
import random
import time
from datetime import datetime

st.set_page_config(page_title="PRPG: 4-Year Patch", page_icon="🚗", layout="centered")

# Stylizacja: ciemny motyw + fiolet
st.markdown("""
    <style>
    .stApp {
        background-color: #0b0914;
        color: #eae6f2;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        border: 1px solid #9d4edd;
        background-color: #18122b;
        color: #eae6f2;
        font-weight: 600;
        padding: 0.65rem;
        transition: 0.25s;
    }
    .stButton>button:hover {
        background-color: #7b2cbf;
        border-color: #c77dff;
        color: #ffffff;
    }
    .card {
        background-color: #18122b;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #9d4edd;
        margin-bottom: 16px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.4);
    }
    .stat-box {
        background-color: #18122b;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #3c096c;
    }
    a {
        color: #c77dff !important;
        text-decoration: none;
        font-weight: bold;
    }
    a:hover {
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 0
if "last_roll" not in st.session_state:
    st.session_state.last_roll = None

# Obliczanie czasu od comebacku (14.11.2026 14:12)
comeback_date = datetime(2026, 11, 14, 14, 12)
now = datetime.now()
diff = now - comeback_date
days_since = max(diff.days, 0)
hours_since = max(int(diff.total_seconds() // 3600), 0)

st.title("🚗 PRPG: 4-Year Anniversary Hub")
st.caption("Patch: Comeback as hell | Gracz: **Monika (ara.2363)**")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎮 Quest", 
    "⏳ Statystyki & Czas", 
    "🎧 Nasza Playlista", 
    "🎰 Generator", 
    "🔒 Wiadomość"
])

# ==========================================
# ZAKŁADKA 1: QUEST
# ==========================================
with tab1:
    progress = min(st.session_state.step / 4, 1.0)
    st.progress(progress)

    if st.session_state.step == 0:
        st.markdown("""
        <div class="card">
        <h4>Wykryto 4. rocznicę znajomości (z lekkim 2-letnim opóźnieniem XD)</h4>
        Zanim odbierzesz nagrodę za ten cały rollercoaster, musisz przejść szybką weryfikację. 
        Zero spinki i bez żadnego zlewania tekstu na akapity, obiecuję :3
        </div>
        """, unsafe_allow_html=True)
        if st.button("🚀 Odpal weryfikację"):
            st.session_state.step = 1
            st.rerun()

    elif st.session_state.step == 1:
        st.subheader("Etap 1/4: Rutyna na PRPG")
        st.write("Masz wolny dzień. Co robi prawdziwa Pani Menadżer po wejściu na serwer?")
        if st.button("⛏️ Siedzi 8h na kopce, dopóki MTA nie wywali crasha na ziemniaku"):
            st.session_state.step = 2
            st.rerun()
        if st.button("🚓 Robi pościg z SAPD i wbija 3:0 dla siebie (mustwiny płaczą)"):
            st.session_state.step = 2
            st.rerun()
        if st.button("🍄 Zbiera gziby o 9:00 rano i klnie pod nosem"):
            st.session_state.step = 2
            st.rerun()

    elif st.session_state.step == 2:
        st.subheader("Etap 2/4: Muzyka i Kultura")
        st.write("Idziesz na koncert, miało być ciężkie granie, a leci jakaś wixa. Co robisz?")
        if st.button("🍺 Dwa piwa, powrót do domu i odpalenie Celldwellera / Avenged Sevenfold"):
            st.session_state.step = 3
            st.rerun()
        if st.button("📞 Dzwonię po Sanepik (jaki sanepik?!)"):
            st.session_state.step = 3
            st.rerun()

    elif st.session_state.step == 3:
        st.subheader("Etap 3/4: Szybki check dynamiki")
        st.write("Kto tu tak naprawdę ma władzę, kiedy piszemy do 2 w nocy i nie da się potem wstać rano?")
        if st.button("👑 Wiadomo, że Pani Menadżer – wystarczy jedno spojrzenie"):
            st.session_state.step = 4
            st.rerun()
        if st.button("🐶 Obie wiemy, kto tu jest 'good girl'"):
            st.session_state.step = 4
            st.rerun()

    elif st.session_state.step == 4:
        st.balloons()
        st.markdown("""
        <div class="card">
        <h3>🎉 Quest ukończony w 100%</h3>
        W zasadzie to nie miałam wątpliwości, że zdasz :3 Wybierz sobie nagrodę, zrób screena i wyślij mi na DC, żebym wiedziała co mam ogarnąć:
        </div>
        """, unsafe_allow_html=True)

        voucher = st.radio(
            "Dostępne vouchery:",
            [
                "🚚 Konwój lawetami + muzyka z NFS w tle (obiecuję nie rozbić się na pierwszym słupie)",
                "☕ Kawusia (dla mnie) i piwko (dla Ciebie) na wieczornym posiedzeniu",
                "💐 Bukiet azjatyckich fioletowych lilii + zero marudzenia z mojej strony przez 24h",
                "🍝 Makaron albo rybka (byle bez wzywania Sanepiku)"
            ]
        )
        if st.button("🎁 Zatwierdź wybór"):
            st.success(f"Zapisano: **{voucher}**. Czekam na screena na DC 🙂‍↔️")

        if st.button("🔄 Jeszcze raz"):
            st.session_state.step = 0
            st.rerun()

# ==========================================
# ZAKŁADKA 2: STATYSTYKI & LICZNIK CZASU
# ==========================================
with tab2:
    st.subheader("⏳ Licznik od wielkiego comebacku (14.11.2026)")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="stat-box"><h2>{days_since} dni</h2><p>Odkąd napisałaś „comeback as hell”</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-box"><h2>~{hours_since} h</h2><p>Przegadanych i przegranych razem</p></div>', unsafe_allow_html=True)

    st.write("")
    st.subheader("📊 Statystyki 4 lat w skrócie")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="stat-box"><h3>4 Lata</h3><p>Od pierwszego spotkania na PRPG</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="stat-box"><h3>3 : 0</h3><p>Wynik ucieczek przed SAPD</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><h3>2 Lata</h3><p>Przerwy (najlepszy powrót)</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="stat-box"><h3>100%</h3><p>Zgodności muzycznej (NFS & Metal)</p></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="card">
    <b>Osiągnięcia odblokowane w tym miesiącu:</b><br>
    ✅ <i>Roztopienie lodowca</i> – rzadkość, bo zazwyczaj mam wyjebane w ludzi<br>
    ✅ <i>Zero filtra</i> – rozmowy o wszystkim, przy których czas spierdala 10x szybciej<br>
    ✅ <i>Wiking & Oksanka</i> – poznanie najlepszego lore z gastro<br>
    ✅ <i>Infinite IQ Talk</i> – gadanie do 3 w nocy, a potem zdychamy rano
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 3: MINI-PLAYLISTA
# ==========================================
with tab3:
    st.subheader("🎧 Nasza składanka (YT / YT Music)")
    st.write("Kawałki, które się przewijały przez ostatnie tygodnie – od klasyków z NFS po nocne wrzutki:")

    st.markdown("""
    <div class="card">
    <b>💿 Główna playlista (YT Music):</b><br>
    👉 <a href="https://youtube.com" target="_blank">m. (Playlist • Aleksja)</a><br><br>
    
    <b>🔥 Twoje wrzutki (NFS & cięższe klimaty):</b><br>
    • <a href="https://youtube.com" target="_blank">Avenged Sevenfold – Blinded in Chains</a><br>
    • <a href="https://youtube.com" target="_blank">Bullet For My Valentine – Hand Of Blood</a><br>
    • <a href="https://youtube.com" target="_blank">Mudvayne – Determined</a><br>
    • <a href="https://youtube.com" target="_blank">The F-Ups – Lazy Generation</a><br><br>

    <b>🖤 Moje wrzutki & nasze klimaty:</b><br>
    • <a href="https://youtube.com" target="_blank">Damiano David – The First Time</a><br>
    • <a href="https://youtube.com" target="_blank">Muse – Plug In Baby</a><br>
    • <a href="https://youtube.com" target="_blank">Motionless In White – Cyberhex</a><br><br>

    <b>🤡 Bonus (dla koneserów kultury):</b><br>
    • <a href="https://youtube.com" target="_blank">Mongolian Jingle Bells (easter egg na salę)</a><br>
    • <a href="https://youtube.com" target="_blank">DJ jebany śmieć (Major Suchodolski remix)</a>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 4: GENERATOR AKTYWNOŚCI
# ==========================================
with tab4:
    st.subheader("🎰 Co robimy dzisiaj? Wylosuj")
    st.write("Jak po robocie nie chce Ci się myśleć, to niech los wybierze:")

    activities = [
        "🚚 **Konwój lawetami na PRPG** – Ty prowadzisz, ja staram się nie rozwalić na słupie odpisując Ci na DC.",
        "🚓 **Prowokacja SAPD** – wbijamy 4:0, ale tym razem nie dajemy się złapać.",
        "🎵 **Wymiana nut z NFS i metalu** – wrzucamy po 3 kawałki i sprawdzamy, co bardziej masuje mózg.",
        "⛏️ **Szybka kopka na 15 minut** – ja stoję przed wejściem i dotrzymuję Ci towarzystwa.",
        "📺 **Seans Szkolnej 17 / Klocucha** – odmóżdżenie totalne po ciężkim dniu w gastro.",
        "💬 **Chill na czacie bez żadnej spinki** – zero ciężkich tematów, tylko memy i głupoty."
    ]

    if st.button("🎲 Losuj plan na dziś"):
        with st.spinner("Losowanie..."):
            time.sleep(0.4)
        st.session_state.last_roll = random.choice(activities)

    if st.session_state.last_roll:
        st.markdown(f'<div class="card">{st.session_state.last_roll}</div>', unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 5: UKRYTA WIADOMOŚĆ
Używaj kodu z rozwagą.

==========================================

with tab5:
st.subheader("🔒 Bez presji")
st.write("Nie będzie żadnej ściany tekstu, żeby Cię głowa nie rozbolała :3 Otwórz jak będziesz mieć nastrój.")
if st.toggle("🔓 Otwórz wiadomość"):
st.markdown("""

Hej Monika,


W zasadzie to nie umiem w krótkie formy, ale dla Ciebie się postaram XD
Chciałam Ci tylko powiedzieć, że mega się cieszę, że wróciłaś po tych 2 latach i że mamy taki kontakt, jaki mamy.


Wiesz, że ja zazwyczaj mam wyjebane w ludzi i trzymam dystans, ale przy Tobie po prostu mam spokój w głowie i mogę być sobą.
Dzięki za wszystkie rozmowy do rana, wspólne lawety, pościgi i za to, że nie uciekasz, jak czasem za bardzo overthinkuję.


Step by step, bez żadnej presji – fajnie, że jesteś. 💜

— Aleksja

""", unsafe_allow_html=True)
