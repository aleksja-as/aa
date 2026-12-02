import os
import hmac
import random
import time
from datetime import datetime
import streamlit as st

st.set_page_config(page_title="PRPG: 4-Year Patch", page_icon="🚗", layout="centered")

# ==========================================
# STYLE: CIEMNY MOTYW + FIOLET
# ==========================================
st.markdown("""
    <style>
    .stApp {
        background-color: #0b0914;
        color: #eae6f2;
    }
    section[data-testid="stSidebar"] {
        background-color: #120d21;
        border-right: 1px solid #3c096c;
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
    .voucher-card {
        background: linear-gradient(135deg, #1b1136 0%, #2b124c 100%);
        padding: 22px;
        border-radius: 14px;
        border: 2px dashed #c77dff;
        margin: 14px 0;
        box-shadow: 0 6px 24px rgba(157, 78, 221, 0.25);
    }
    .stat-box {
        background-color: #18122b;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #3c096c;
    }
    .sidebar-box {
        background-color: #18122b;
        padding: 14px;
        border-radius: 10px;
        border: 1px solid #5a189a;
        margin-bottom: 12px;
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

# ==========================================
# INICJALIZACJA STANU SESJI
# ==========================================
defaults = {
    "authenticated": False,
    "step": 0,
    "selected_voucher": None,
    "last_roll": None,
    "last_quote": None,
    "chase_step": 0,
    "chase_fuel": 22,
    "chase_log": [],
    "chase_outcome": None,
    "sapd_wins": 3,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ==========================================
# GLOBALNE HASŁO DO CAŁEJ APLIKACJI
# ==========================================
try:
    APP_PASSWORD = str(st.secrets["APP_PASSWORD"])
except Exception:
    APP_PASSWORD = "pątą"

if not st.session_state.authenticated:
    st.title("🔒 PRPG: Strefa Prywatna")
    st.markdown("""
    <div class="card">
    <h4>Wstęp tylko dla Pani Menadżer</h4>
    Żadne dane nie wyciekają na forum ani na /g, obiecuję :3<br>
    <i>Podpowiedź: co przywlekłam z morza pod Twój dom w Las Venturas?</i>
    </div>
    """, unsafe_allow_html=True)

    pwd_input = st.text_input("Hasło dostępu:", type="password", placeholder="••••")
    if st.button("🔓 Wejdź na serwer"):
if hmac.compare_digest(
            pwd_input.strip().lower().encode("utf-8"),
            APP_PASSWORD.strip().lower().encode("utf-8")
        ):            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Nieprawidłowe hasło. Mustwiny z SAPD i konfidenci z ucha nie mają tu wstępu XD")
    st.stop()

# ==========================================
# OBLICZANIE CZASU OD COMEBACKU (14.11.2026 14:12)
# ==========================================
comeback_date = datetime(2026, 11, 14, 14, 12)
now = datetime.now()
diff = now - comeback_date
days_since = max(diff.days, 0)
hours_since = max(int(diff.total_seconds() // 3600), 0)

# ==========================================
# PANEL BOCZNY: KARTA POSTACI
# ==========================================
with st.sidebar:
    st.markdown("### 🪪 Karta Postaci")
    st.markdown(f"""
    <div class="sidebar-box">
        <b>Gracz:</b> Monika (<code>ara.2363</code>)<br>
        <b>Ranga:</b> Towarzyszka Menadżer<br>
        <b>Baza:</b> Gastro &amp; Kopalnia LV<br>
        <b>Garaż:</b> Golf / Infek / Sultan / Laweta<br>
        <b>Bilans SAPD:</b> <span style="color:#c77dff;"><b>{st.session_state.sapd_wins} : 0</b></span><br>
        <b>Status:</b> <i>Oguem całe te</i>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-box">
        <b>⚡ Szybkie staty:</b><br>
        • Od comebacku: <b>{days_since} dni</b><br>
        • Tolerancja na „haha”: <b>0%</b><br>
        • Poziom Szkolnej: <b>Choroszcz 100%</b><br>
        • Ulubione kwiaty: <b>Fioletowe lilie</b><br>
        • Ulubione żelki: <b>Kwaśne (ryj wykręca)</b>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚪 Wyloguj"):
        st.session_state.authenticated = False
        st.rerun()

# ==========================================
# NAGŁÓWEK GŁÓWNY
# ==========================================
st.title("🚗 PRPG: 4-Year Anniversary Hub")
st.caption("Patch: Comeback as hell | Gracz: **Monika (ara.2363)** | Bez ściany tekstu, obiecuję :3")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🎮 Quest",
    "🚓 Pościg 4:0",
    "🎰 Mood & Plan",
    "🎧 Playlista",
    "⏳ Staty & Lore",
    "🔒 Wiadomość"
])

# ==========================================
# ZAKŁADKA 1: QUEST + VOUCHER CARD
# ==========================================
with tab1:
    progress = min(st.session_state.step / 4, 1.0)
    st.progress(progress)

    if st.session_state.step == 0:
        st.markdown("""
        <div class="card">
        <h4>Wykryto 4. rocznicę znajomości (z lekkim 2-letnim opóźnieniem XD)</h4>
        Zanim odbierzesz nagrodę za ten cały rollercoaster, szybka weryfikacja z życia serwera, gastro i Szkolnej 17.
        Zero spinki i bez zlewania tekstu na akapity, żeby głowa nie rozbolała :3
        </div>
        """, unsafe_allow_html=True)
        if st.button("🚀 Odpal weryfikację"):
            st.session_state.step = 1
            st.rerun()

    elif st.session_state.step == 1:
        st.subheader("Etap 1/4: Rutyna na PRPG")
        st.write("Masz wolny dzień. Co robi prawdziwa Pani Menadżer po wejściu na serwer?")
        if st.button("⛏️ Kopie 2 tony żelaza na kopce, dopóki MTA nie wywali crasha na ziemniaku"):
            st.session_state.step = 2
            st.rerun()
        if st.button("🚓 Robi pościg z SAPD i gnoi mustwiny (3:0 dla siebie)"):
            st.session_state.step = 2
            st.rerun()
        if st.button("🍄 Zbiera gziby o 9:00 rano na daily i klnie pod nosem"):
            st.session_state.step = 2
            st.rerun()

    elif st.session_state.step == 2:
        st.subheader("Etap 2/4: Muzyka i Szkolna")
        st.write("Idziesz na koncert, miało być ciężkie granie, a leci jakaś wixa. Do tego szef dzwoni w dzień wolny:")
        if st.button("🍺 Dwa piwa, powrót do domu i odpalenie Celldwellera / Avenged Sevenfold"):
            st.session_state.step = 3
            st.rerun()
        if st.button("📞 Odbieram 'HALO HALO, ODCZEP SIĘ ODE MNIE' i wzywam Sanepik (jaki sanepik?!)"):
            st.session_state.step = 3
            st.rerun()

    elif st.session_state.step == 3:
        st.subheader("Etap 3/4: Gastro Boss Fight")
        st.write("Niedziela, wbijają kościółkowe rodzinki i gość o 20:55 pyta, czy 'fish and chips' to kurczak. Reakcja?")
        if st.button("🐟 'Łupacz w cieście, masz opis obok' + szybkie spojrzenie Pani Menadżer"):
            st.session_state.step = 4
            st.rerun()
        if st.button("🍲 'Towarzyszko, wyślijcie stany, spasiba!' + dobrze przyprawiony żurek Marysi"):
            st.session_state.step = 4
            st.rerun()

    elif st.session_state.step == 4:
        st.markdown("""
        <div class="card">
        <h3>🎉 Quest ukończony w 100%</h3>
        W zasadzie to nie miałam wątpliwości, że zdasz :3 Wybierz sobie nagrodę i wygeneruj voucher:
        </div>
        """, unsafe_allow_html=True)

        voucher = st.radio(
            "Dostępne vouchery:",
            [
                "🏎️ Prywatna lekcja driftu moim nowym autem (Ty uczysz mnie latać bokiem, a ja staram się nie skasować pierwszej latarni w LV)",
                "🚚 Konwój lawetami + muzyka z NFS (obiecuję nie stać rozjebana na słupie odpisując na DC)",
                "🍺 Piwko (Garage cytrynowe) albo kawusia + kwaśne żelki wykręcające ryj",
                "💐 Bukiet azjatyckich fioletowych lilii + zero afer kubkowych przez 24h",
                "🍝 Makaron puttanesca albo rybka z woka (dobrze przyprawiona, bez wzywania Sanepiku)"
            ]
        )

        if st.button("🎁 Generuj kartę vouchera"):
            st.session_state.selected_voucher = voucher
            st.balloons()

        if st.session_state.selected_voucher:
            code_id = f"#PRPG-4Y-{abs(hash(st.session_state.selected_voucher)) % 9000 + 1000}"
            st.markdown(f"""
            <div class="voucher-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="color:#c77dff; font-weight:700; letter-spacing:1px;">OFICJALNY VOUCHER PRPG</span>
                    <span style="background:#3c096c; padding:3px 10px; border-radius:20px; font-size:0.8rem;">{code_id}</span>
                </div>
                <h4 style="margin-top:12px; color:#ffffff;">{st.session_state.selected_voucher}</h4>
                <p style="margin-bottom:0; color:#d8cce8; font-size:0.9rem;">
                    <b>Właściciel:</b> Monika (ara.2363) &nbsp;|&nbsp; <b>Ważność:</b> Bezterminowy<br>
                    <i>Zrób screena tej karty i rzuć na DC, żebym wiedziała, co ogarnąć 🙂‍↔️</i>
                </p>
            </div>
            """, unsafe_allow_html=True)

        if st.button("🔄 Przejdź quest jeszcze raz"):
            st.session_state.step = 0
            st.session_state.selected_voucher = None
            st.rerun()

# ==========================================
# ZAKŁADKA 2: MINI-GRA POŚCIG 4:0 + KLIP JAZDY
# ==========================================
with tab2:
    st.subheader("🚓 Symulator Pościgu: Walka o 4:0 z SAPD")

    if st.session_state.chase_step == 0:
        st.markdown("""
        <div class="card">
        <b>Sytuacja początkowa:</b> Wyjeżdżasz z przecho w LV. Paliwo: <b>22%</b>.<br>
        Nagle za plecami odpalają się syreny – mustwiny pamiętają ostatnie 3:0 i chcą rewanżu.
        Dasz radę dowieźć czwarte zwycięstwo?
        </div>
        """, unsafe_allow_html=True)
        if st.button("🔥 Wciskam gaz do dechy"):
            st.session_state.chase_step = 1
            st.session_state.chase_fuel = 22
            st.session_state.chase_log = ["🚨 Start pościgu w Las Venturas. Paliwo: 22%."]
            st.session_state.chase_outcome = None
            st.rerun()

    elif st.session_state.chase_step == 1:
        st.info(f"⛽ Paliwo: {st.session_state.chase_fuel}% | 🚓 SAPD siedzi na zderzaku")
        st.write("**Ruch 1:** Zbliżasz się do rozjazdu na Julius Thruway. Co robisz?")
        if st.button("⛽ Szybki zjazd na stację (Przed odłożeniem węża wyłoncz ponpe!)"):
            st.session_state.chase_fuel += 40
            st.session_state.chase_log.append("⛽ Błyskawiczne tankowanie (+40% paliwa) i komunikat na stacji zaliczony, zanim wysiedli z radiowozu!")
            st.session_state.chase_step = 2
            st.rerun()
        if st.button("🏎️ Pełna pizda autostradą LV przy akompaniamencie Avenged Sevenfold"):
            st.session_state.chase_fuel -= 10
            st.session_state.chase_log.append("🎵 Przyśpieszasz na pełnej – przez CB leci 'HALO HALO, CZŁOWIEKU ODCZEP SIĘ ODE MNIE'!")
            st.session_state.chase_step = 2
            st.rerun()

    elif st.session_state.chase_step == 2:
        st.info(f"⛽ Paliwo: {st.session_state.chase_fuel}% | ⚠️ MTA lekko chrupie na ziemniaku")
        st.write("**Ruch 2:** Przed Tobą zjazd koło siedziby firmy i blokada SAPD. Jak to rozgrywasz?")
        if st.button("🛞 Skok przez krawężnik i ciasny nawrót bokiem między słupkami"):
            st.session_state.chase_log.append("💥 Idealny drift! Radiowóz SAPD wbił się w barierki, a Ty znikasz w zaułkach LV. Oguem całe te, bóg zapłać!")
            st.session_state.chase_outcome = "win"
            st.session_state.sapd_wins = 4
            st.session_state.chase_step = 3
            st.rerun()
        if st.button("👀 Zerkasz na drugi monitor odpisać na DC w środku zakrętu"):
            st.session_state.chase_log.append("🙃 Zerknęłaś na DC... laweta robi potrójne salto przy siedzibie firmy i ląduje na dachu!")
            st.session_state.chase_outcome = "crash"
            st.session_state.chase_step = 3
            st.rerun()

    elif st.session_state.chase_step == 3:
        for entry in st.session_state.chase_log:
            st.write(entry)

        if st.session_state.chase_outcome == "win":
            st.success("🏆 WYNIK: 4 : 0 DLA PANI MENADŻER! Mustwiny znowu płaczą na /g i dzwonią z ucha.")
        else:
            st.warning("💥 DACHOWANIE ARTYSTYCZNE! Ale spokojnie – wypadki zdarzają się najlepszym XD")

        if st.button("🔁 Powtórz pościg"):
            st.session_state.chase_step = 0
            st.rerun()

    video_candidates = ["skill_jazdy.mp4", "clip.mp4", "Clip.mp4", "nagranie.mp4"]
    found_video = next((f for f in video_candidates if os.path.exists(f)), None)

    if found_video:
        st.divider()
        st.subheader("🎥 Archiwum Skilla Jazdy (LV, okolice Siedziby Firmy)")
        st.caption("Dowód rzeczowy z trasy – 10/10 za styl lądowania na dachu XD")
        st.video(found_video)

# ==========================================
# ZAKŁADKA 3: MOOD CHECK & GENERATOR PLANU
# ==========================================
with tab3:
    st.subheader("🔋 Mood Check po robocie / kopce")
    energia = st.slider("Ile masz dzisiaj baterii?", 0, 100, 50)

    if energia < 30:
        mood_msg = "🪫 <b>Tryb regeneracji (0–29%):</b> Zero wysiłku. Koc-tortilla, piwko/kawa, Szkolna 17 w tle i odpoczynek od ludzi (telefon w kąt)."
        pool = [
            "📺 <b>Seans Szkolnej 17</b> – Major gotuje („dobrze przyprawiłem?”), afera kubkowa i totalne odmóżdżenie po gastro.",
            "🍺 <b>Garage cytrynowy + cisza</b> – zero dzwonienia z roboty, jak ktoś zadzwoni to odbierasz: „HALO HALO, ODCZEP SIĘ ODE MNIE”.",
            "🛌 <b>Tryb Purrito</b> – zwinięcie się w koc, kwaśne żelki i wyjazd mentalny do Choroszczy."
        ]
    elif energia <= 70:
        mood_msg = "⚡ <b>Tryb chill (30–70%):</b> Idealnie na spokojne posiedzenie, kopkę albo wymianę nutek."
        pool = [
            "⛏️ <b>Szybka kopka / przetapianie żelaza</b> – ja stoję przed wejściem i dotrzymuję Ci towarzystwa.",
            "🎵 <b>Wymiana nut z NFS, metalu i Majora</b> – wrzucamy po 3 kawałki i sprawdzamy, co lepiej masuje mózg.",
            "🍝 <b>Gastro Chill</b> – makaron puttanesca albo łupacz z woka (tylko dobrze przyprawiony, żeby nie wzywać Sanepiku)."
        ]
    else:
        mood_msg = "🔥 <b>Tryb Full Power (71–100%):</b> Pora uziemić paru poczutych albo pouczyć mnie driftu!"
        pool = [
            "🏎️ <b>Szkoła driftu moim nowym autem</b> – Ty uczysz mnie latać bokiem na LV, a ja próbuję nie owinąć się o pierwszą latarnię.",
            "🚚 <b>Konwój lawetami na PRPG</b> – Ty prowadzisz, ja staram się nie rozwalić odpisując na DC.",
            "🚓 <b>Prowokacja SAPD</b> – wbijamy kolejne punkty do bilansu (tym razem wyłanczamy ponpe po tankowaniu)."
        ]

    st.markdown(f'<div class="card">{mood_msg}</div>', unsafe_allow_html=True)

    st.subheader("🎰 Losuj konkretny plan na dziś")
    all_activities = pool + [
        "🧠 <b>Infinite IQ Talk</b> – gadamy o głupotach aż dobijemy razem +2 pkt IQ ponad pana doktora psychologii.",
        "🎙️ <b>Kandydat na kandydata</b> – przegląd najgłubszych klasyków ze Szkolnej 17 (pingwinówka opcjonalnie)."
    ]

    if st.button("🎲 Losuj aktywność pod obecny humor"):
        with st.spinner("Losowanie..."):
            time.sleep(0.35)
        st.session_state.last_roll = random.choice(all_activities)

    if st.session_state.last_roll:
        st.markdown(f'<div class="card">{st.session_state.last_roll}</div>', unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 4: NASZE WRZUTKI (BEZ STAREJ PLAYLISTY)
# ==========================================
with tab4:
    st.subheader("🎧 Nasze wrzutki (YT / YT Music)")
    st.write("Kawałki, które się przewijały przez ostatnie tygodnie – od NFS po klasyki ze Szkolnej 17:")

    tracks = {
        "Avenged Sevenfold – Blinded in Chains (NFS Most Wanted)": "https://www.youtube.com/watch?v=TYgxM_suaUw",
        "Bullet For My Valentine – Hand Of Blood": "https://www.youtube.com/watch?v=c0SrxSMHDmE",
        "Mudvayne – Determined": "https://www.youtube.com/watch?v=8c9O2MXnJCY",
        "Mudvayne – Happy?": "https://www.youtube.com/watch?v=gYED_UYMaXQ",
        "The F-Ups – Lazy Generation": "https://www.youtube.com/watch?v=7jJjjXajr3E",
        "Hadouken! – Bombshock": "https://www.youtube.com/watch?v=osY6anzQ7Uk",
        "Faith No More – Midlife Crisis": "https://www.youtube.com/watch?v=U8b88US-6ts",
        "Muse – Plug In Baby": "https://www.youtube.com/watch?v=dbB-mICjkQM",
        "Motionless In White – Cyberhex": "https://www.youtube.com/watch?v=YmjQVRtxS4E",
        "Static-X – Love Dump": "https://www.youtube.com/watch?v=LJsQEaJUzIQ",
        "The Warning – Automatic Sun": "https://www.youtube.com/watch?v=QoNxQOvjAAY",
        "Nomy – Cocaine": "https://www.youtube.com/watch?v=Bjadoqjdz2c",
        "JP THE WAVY – Neo Gal Wop (tłusty japoński bit XD)": "https://www.youtube.com/watch?v=nEIPedZCEFE",
        "Chinese Rap (klasyczek)": "https://www.youtube.com/watch?v=rShjZ_op1V8",
        "Mongolian Jingle Bells (easter egg na salę)": "https://www.youtube.com/watch?v=pXcEZlLJF0g",
        "Major śpiewa (stanik na scenę)": "https://www.youtube.com/watch?v=33V3BLo0m1M",
        "Major Suchodolski – Dobrze przyprawiłem": "https://www.youtube.com/watch?v=5Wsi8p9Oibs",
        "Krzysztof Kononowicz – HALO HALO": "https://www.youtube.com/watch?v=LqkdhdkR84M",
        "Kononowicz w stroju biedronki": "https://www.youtube.com/watch?v=7CJhaFEyy3c",
        "Klocuch – Durny babsztyl": "https://www.youtube.com/watch?v=Mcrr4fvvAbk",
        "DJ jebany śmieć (Major Suchodolski remix)": "https://www.youtube.com/watch?v=cfmLOU4O6Vg",
    }

    selected_track = st.selectbox("▶️ Odpal wybrany kawałek bezpośrednio tutaj:", list(tracks.keys()))
    st.video(tracks[selected_track])

    st.markdown("""
    <div class="card">
    <b>🔥 Twoje wrzutki (NFS &amp; cięższe klimaty):</b><br>
    • <a href="https://www.youtube.com/watch?v=TYgxM_suaUw" target="_blank">Avenged Sevenfold – Blinded in Chains</a><br>
    • <a href="https://www.youtube.com/watch?v=c0SrxSMHDmE" target="_blank">Bullet For My Valentine – Hand Of Blood</a><br>
    • <a href="https://www.youtube.com/watch?v=8c9O2MXnJCY" target="_blank">Mudvayne – Determined</a> &amp; <a href="https://www.youtube.com/watch?v=gYED_UYMaXQ" target="_blank">Happy?</a><br>
    • <a href="https://www.youtube.com/watch?v=7jJjjXajr3E" target="_blank">The F-Ups – Lazy Generation</a><br>
    • <a href="https://www.youtube.com/watch?v=osY6anzQ7Uk" target="_blank">Hadouken! – Bombshock</a> &amp; <a href="https://www.youtube.com/watch?v=U8b88US-6ts" target="_blank">Faith No More – Midlife Crisis</a><br><br>
    <b>🖤 Moje wrzutki &amp; nasze klimaty:</b><br>
    • <a href="https://www.youtube.com/watch?v=dbB-mICjkQM" target="_blank">Muse – Plug In Baby</a><br>
    • <a href="https://www.youtube.com/watch?v=YmjQVRtxS4E" target="_blank">Motionless In White – Cyberhex</a><br>
    • <a href="https://www.youtube.com/watch?v=LJsQEaJUzIQ" target="_blank">Static-X – Love Dump</a><br>
    • <a href="https://www.youtube.com/watch?v=QoNxQOvjAAY" target="_blank">The Warning – Automatic Sun</a><br>
    • <a href="https://www.youtube.com/watch?v=Bjadoqjdz2c" target="_blank">Nomy – Cocaine</a><br><br>
    <b>🤡 Szkolna 17 &amp; Kącik Konesera Kultury:</b><br>
    • <a href="https://www.youtube.com/watch?v=33V3BLo0m1M" target="_blank">Major śpiewa</a> &amp; <a href="https://www.youtube.com/watch?v=5Wsi8p9Oibs" target="_blank">Dobrze przyprawiłem</a><br>
    • <a href="https://www.youtube.com/watch?v=LqkdhdkR84M" target="_blank">Kononowicz – HALO HALO</a> &amp; <a href="https://www.youtube.com/watch?v=7CJhaFEyy3c" target="_blank">Strój biedronki</a><br>
    • <a href="https://www.youtube.com/watch?v=cfmLOU4O6Vg" target="_blank">DJ jebany śmieć (Major Suchodolski remix)</a><br>
    • <a href="https://www.youtube.com/watch?v=Mcrr4fvvAbk" target="_blank">Klocuch – Durny babsztyl</a> &amp; <a href="https://www.youtube.com/watch?v=pXcEZlLJF0g" target="_blank">Mongolian Jingle Bells</a><br>
    • <a href="https://www.youtube.com/watch?v=nEIPedZCEFE" target="_blank">JP THE WAVY – Neo Gal Wop</a> &amp; <a href="https://www.youtube.com/watch?v=rShjZ_op1V8" target="_blank">Chinese Rap</a>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 5: STATYSTYKI & LORE
# ==========================================
with tab5:
    st.subheader("⏳ Licznik od wielkiego comebacku (14.11.2026)")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="stat-box"><h2>{days_since} dni</h2><p>Odkąd napisałaś „comeback as hell”</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-box"><h2>~{hours_since} h</h2><p>Przegadanych i przegranych razem</p></div>', unsafe_allow_html=True)

    st.write("")
    st.subheader("📊 Statystyki 4+ lat w skrócie")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="stat-box"><h3>4+ Lata</h3><p>Od pierwszego spotkania na PRPG</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown(f'<div class="stat-box"><h3>{st.session_state.sapd_wins} : 0</h3><p>Wynik ucieczek przed SAPD</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><h3>2 Lata</h3><p>Przerwy (najlepszy powrót)</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="stat-box"><h3>+2 IQ</h3><p>Przewagi nad panem doktorem psychologii</p></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="card">
    <b>Osiągnięcia odblokowane w ostatnim czasie:</b><br>
    ✅ <i>Roztopienie lodowca</i> – rzadkość, bo zazwyczaj mam wyjebane w ludzi<br>
    ✅ <i>Gastro Uniwersum</i> – poznanie Oksanki, Wikinga i „Marysiu, nie mówię Ci jak masz żurek doprawiać”<br>
    ✅ <i>Szkolna 17 Core</i> – afera kubkowa, „HALO HALO”, „dobrze przyprawiłem?” i bilet w jedną stronę do Choroszczy<br>
    ✅ <i>Anty-Sanepik</i> – „jaki sanepik?!” i wywózka brokułów na kukirinie<br>
    ✅ <i>Infinite IQ Talk</i> – gadanie do 2–3 w nocy, a potem zdychamy rano przed robotą
    </div>
    """, unsafe_allow_html=True)

    if st.button("🗣️ Wylosuj złoty cytat"):
        quotes = [
            "„Aa... sanepik? JAKI SANEPIK?!”",
            "„HALO HALO, CZŁOWIEKU ODCZEP SIĘ ODE MNIE!”",
            "„Przed odłożeniem węża wyłoncz ponpe!”",
            "„Towarzyszko, jak będziecie na lokalu to wyślijcie stany, spasiba.”",
            "„Dobrze przyprawiłem? Afera kubkowa będzie!”",
            "„Ostatni chuj polski, kandydat na kandydata.”",
            "„Oguem całe te, bóg zapłać i nara frajerom.”"
        ]
        st.session_state.last_quote = random.choice(quotes)

    if st.session_state.last_quote:
        st.info(st.session_state.last_quote)

# ==========================================
# ZAKŁADKA 6: UKRYTA WIADOMOŚĆ NA KŁÓDKĘ
# ==========================================
with tab6:
    st.subheader("🔒 Bez presji")
    st.write("Nie będzie żadnej ściany tekstu, żeby Cię głowa nie rozbolała :3 Otwórz jak będziesz mieć nastrój.")

    secret_key = st.text_input(
        "🔑 Podaj hasło (podpowiedź: „jaki ...?!” – czyli kto grozi kontrolą w gastro):",
        type="password",
        placeholder="wpisz tutaj..."
    )

    if secret_key:
        if secret_key.strip().lower() in ["sanepik", "sanepid"]:
            st.success("🔓 Odblokowano!")
            st.markdown("""
            <div class="card">
            Hi princess,<br><br>
            W zasadzie to nie umiem w krótkie formy, ale dla Ciebie się postaram...<br>
            Chciałam Ci tylko powiedzieć, że bardzo się cieszę, że wróciłyśmy po tych 2 latach i że mamy taki kontakt, jaki mamy.<br><br>
            Wiesz, że ja zazwyczaj mam wyjebane w ludzi i trzymam dystans, ale przy Tobie po prostu mam spokój w głowie i mogę być sobą.
            Dziękuję za wszystkie rozmowy do rana, wspólne lawety, pościgi i za to, że nie uciekasz, jak czasem za bardzo overthinkuję.<br><br>
            Step by step, bez żadnej presji – fajnie, że jesteś. 💜<br><br>
            <b>— Aleksja</b>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Nie to słowo – podpowiedź: „aa.. sanepik?? JAKI ...?!” 😉")
