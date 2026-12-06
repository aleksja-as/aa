import os
import hmac
import random
import time
from datetime import datetime
import streamlit as st

st.set_page_config(page_title="PRPG: 4-Year Patch", page_icon="🚗", layout="centered")

APP_VERSION = "v9_4year_anniversary"

# ==========================================
# STYLE: CIEMNY MOTYW + FIOLET + CUSTOM HUD
# ==========================================
st.markdown("""
    <style>
    .stApp {
        background-color: #0b0914;
        color: #eae6f2;
    }
    header[data-testid="stHeader"] {
        background-color: rgba(11, 9, 20, 0.85) !important;
    }
    section[data-testid="stSidebar"] {
        background-color: #100b1e;
        border-right: 1px solid #3c096c;
    }
    button[data-baseweb="tab"] {
        color: #a99bc7 !important;
        font-weight: 600 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #e0aaff !important;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #9d4edd !important;
    }
    div[data-testid="stProgress"] > div > div > div > div {
        background: linear-gradient(90deg, #7b2cbf, #c77dff) !important;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        border: 1px solid #9d4edd;
        background: linear-gradient(180deg, #1b1432 0%, #140e24 100%);
        color: #eae6f2;
        font-weight: 600;
        padding: 0.65rem;
        transition: 0.2s;
    }
    .stButton>button:hover {
        background: linear-gradient(180deg, #7b2cbf 0%, #5a189a 100%);
        border-color: #e0aaff;
        color: #ffffff;
        box-shadow: 0 0 14px rgba(157, 78, 221, 0.45);
    }
    .card {
        background: linear-gradient(145deg, #17112b 0%, #120d21 100%);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #3c096c;
        border-left: 5px solid #9d4edd;
        margin-bottom: 16px;
        box-shadow: 0 4px 18px rgba(0,0,0,0.45);
    }
    .locked-card {
        background: linear-gradient(145deg, #140f24 0%, #0d0917 100%);
        padding: 24px;
        border-radius: 12px;
        border: 1px dashed #5a189a;
        text-align: center;
        margin: 12px 0;
        color: #c8b6e2;
    }
    .voucher-card {
        background: linear-gradient(135deg, #1b1136 0%, #2d1250 100%);
        padding: 22px;
        border-radius: 14px;
        border: 2px dashed #c77dff;
        margin: 14px 0;
        box-shadow: 0 6px 24px rgba(157, 78, 221, 0.28);
    }
    .stat-box {
        background: linear-gradient(145deg, #18122b 0%, #120d21 100%);
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #4a148c;
    }
    .rpg-card {
        background: linear-gradient(160deg, #1d1438 0%, #120c22 100%);
        border: 1px solid #7b2cbf;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 14px;
        box-shadow: 0 4px 20px rgba(123, 44, 191, 0.2);
    }
    .rpg-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 12px;
        padding-bottom: 12px;
        border-bottom: 1px solid rgba(157, 78, 221, 0.3);
    }
    .rpg-avatar {
        width: 46px;
        height: 46px;
        border-radius: 50%;
        background: linear-gradient(135deg, #9d4edd, #5a189a);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        border: 2px solid #e0aaff;
        flex-shrink: 0;
    }
    .pill {
        display: inline-block;
        background: #2b184a;
        border: 1px solid #7b2cbf;
        color: #e0aaff;
        padding: 2px 9px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 600;
        margin: 2px 3px 2px 0;
    }
    .bar-wrap {
        background: #0b0814;
        border-radius: 999px;
        height: 8px;
        width: 100%;
        overflow: hidden;
        margin: 4px 0 10px 0;
        border: 1px solid #2e1554;
    }
    .bar-fill-purple {
        background: linear-gradient(90deg, #7b2cbf, #c77dff);
        height: 100%;
        border-radius: 999px;
    }
    .bar-fill-green {
        background: linear-gradient(90deg, #2ec4b6, #80ffdb);
        height: 100%;
        border-radius: 999px;
    }
    .bar-fill-amber {
        background: linear-gradient(90deg, #f77f00, #fcbf49);
        height: 100%;
        border-radius: 999px;
    }
    .bar-fill-red {
        background: linear-gradient(90deg, #d90429, #ff4d6d);
        height: 100%;
        border-radius: 999px;
    }
    .hud-box {
        background: linear-gradient(180deg, #161029 0%, #0f0b1c 100%);
        border: 1px solid #7b2cbf;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 16px;
        box-shadow: 0 0 22px rgba(123, 44, 191, 0.2);
    }
    .patch-item {
        background: #140e24;
        border: 1px solid #3c096c;
        border-left: 4px solid #c77dff;
        border-radius: 10px;
        padding: 12px 14px;
        margin-bottom: 10px;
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
# RESET SESJI PRZY NOWEJ WERSJI + INICJALIZACJA
# ==========================================
def reset_chase_state():
    st.session_state.chase_active = False
    st.session_state.chase_turn = 1
    st.session_state.chase_fuel = 40
    st.session_state.chase_hp = 100
    st.session_state.chase_dist = 35
    st.session_state.chase_stars = 3
    st.session_state.chase_event_idx = 0
    st.session_state.chase_log = []
    st.session_state.chase_outcome = None

def reset_mine_state():
    st.session_state.mine_kg = 0
    st.session_state.mine_energy = 100
    st.session_state.mine_mta = 100
    st.session_state.mine_msg = "Stoję przed wejściem na kopalnię LV i pilnuję, żeby nikt Cię nie zaczepiał :3"
    st.session_state.mine_crashed = False
    st.session_state.mine_round_won = False

def reset_all_state():
    st.session_state.app_version = APP_VERSION
    st.session_state.authenticated = False
    st.session_state.admin_mode = False
    st.session_state.step = 0
    st.session_state.selected_voucher = None
    st.session_state.voucher_note = ""
    st.session_state.last_roll = None
    st.session_state.last_gastro_relief = None
    st.session_state.last_quote = None
    st.session_state.sapd_wins = 3
    # Flagi progresji
    st.session_state.quest_done = False
    st.session_state.chase_won = False
    st.session_state.mine_done = False
    st.session_state.quiz_done = False
    # Stan quizu
    st.session_state.quiz_idx = 0
    st.session_state.quiz_score = 0
    st.session_state.quiz_feedback = None
    st.session_state.quiz_round_won = False
    reset_chase_state()
    reset_mine_state()

if st.session_state.get("app_version") != APP_VERSION:
    reset_all_state()

# ==========================================
# GLOBALNE HASŁO DO CAŁEJ APLIKACJI
# ==========================================
try:
    APP_PASSWORD = str(st.secrets["APP_PASSWORD"])
except Exception:
    APP_PASSWORD = "pątą"

ADMIN_PASSWORD = "aleksja"

if not st.session_state.authenticated:
    st.title("🔒 PRPG: Strefa Prywatna")
    st.markdown("""
    <div class="card">
    <h4>Wstęp tylko dla Pani Menadżer (ID: 173)</h4>
    Żadne dane nie wyciekają na forum ani na /g, obiecuję (2FA od Aleksji czuwa :3)<br>
    <i>Podpowiedź: co przywlekłam z morza pod Twój dom w Las Venturas?</i>
    </div>
    """, unsafe_allow_html=True)

    pwd_input = st.text_input("Hasło dostępu:", type="password", placeholder="••••")
    if st.button("🔓 Wejdź na serwer"):
        cleaned = pwd_input.strip().lower().encode("utf-8")
        if hmac.compare_digest(cleaned, APP_PASSWORD.strip().lower().encode("utf-8")):
            st.session_state.authenticated = True
            st.session_state.admin_mode = False
            st.rerun()
        elif hmac.compare_digest(cleaned, ADMIN_PASSWORD.encode("utf-8")):
            st.session_state.authenticated = True
            st.session_state.admin_mode = True
            st.session_state.quest_done = True
            st.session_state.chase_won = True
            st.session_state.mine_done = True
            st.session_state.quiz_done = True
            st.session_state.sapd_wins = 4
            st.rerun()
        else:
            st.error("Nieprawidłowe hasło. Bebek, VineeK i mustwiny z SAPD nie mają tu wstępu XD")
    st.stop()

# ==========================================
# OBLICZANIE CZASU OD COMEBACKU (14.11)
# ==========================================
now = datetime.now()
comeback_date = datetime(2026, 11, 14, 14, 12)
if now < comeback_date:
    fallback_year = now.year - 1 if (now.month, now.day) < (11, 14) else now.year
    comeback_date = datetime(fallback_year, 11, 14, 14, 12)

diff = now - comeback_date
days_since = max(diff.days, 0)
hours_since = max(int(diff.total_seconds() // 3600), 0)

done_count = sum([
    bool(st.session_state.quest_done),
    bool(st.session_state.chase_won),
    bool(st.session_state.mine_done),
    bool(st.session_state.quiz_done),
])
all_done = (done_count == 4)

# ==========================================
# PANEL BOCZNY: KARTA POSTACI (RPG HUD)
# ==========================================
with st.sidebar:
    def status_icon(flag):
        return "✅" if flag else "🔒"

    st.markdown(f"""
    <div class="rpg-card">
        <div class="rpg-header">
            <div class="rpg-avatar">👑</div>
            <div>
                <div style="font-size:1.1rem; font-weight:700; color:#ffffff; line-height:1.1;">Arizona</div>
                <div style="font-size:0.8rem; color:#c77dff;">ID: 173 • @ara.2363</div>
                <div style="font-size:0.72rem; color:#80ffdb; margin-top:2px;">● ONLINE • 4 LATA PATCH</div>
            </div>
        </div>
        <div style="margin-bottom:10px;">
            <span class="pill">🎉 4 Lata (2 AFK)</span>
            <span class="pill">💼 Pani Menadżer</span>
            <span class="pill">⛏️ Kopka LV</span>
            <span class="pill">🏎️ Drift Sensei</span>
            <span class="pill">🔐 2FA Secured</span>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-bottom:12px;">
            <div style="background:#100b1e; padding:8px; border-radius:8px; text-align:center; border:1px solid #3c096c;">
                <div style="font-size:0.7rem; color:#a99bc7;">BILANS SAPD</div>
                <div style="font-size:1.15rem; font-weight:800; color:#e0aaff;">{st.session_state.sapd_wins} : 0</div>
            </div>
            <div style="background:#100b1e; padding:8px; border-radius:8px; text-align:center; border:1px solid #3c096c;">
                <div style="font-size:0.7rem; color:#a99bc7;">PROGRES</div>
                <div style="font-size:1.15rem; font-weight:800; color:#e0aaff;">{done_count} / 4</div>
            </div>
        </div>
        <div style="font-size:0.78rem; color:#d8cce8; margin-bottom:10px;">
            <div style="display:flex; justify-content:space-between;"><span>Skille za kółkiem</span><span>99%</span></div>
            <div class="bar-wrap"><div class="bar-fill-purple" style="width:99%;"></div></div>
            <div style="display:flex; justify-content:space-between;"><span>Cierpliwość do moich alt-tabów</span><span>95%</span></div>
            <div class="bar-wrap"><div class="bar-fill-green" style="width:95%;"></div></div>
            <div style="display:flex; justify-content:space-between;"><span>Tolerancja na „haha” i Bebka</span><span>0%</span></div>
            <div class="bar-wrap"><div class="bar-fill-red" style="width:4%;"></div></div>
        </div>
        <div style="font-size:0.78rem; color:#d8cce8; padding-top:10px; border-top:1px solid rgba(157,78,221,0.25);">
            <div style="font-size:0.72rem; color:#a99bc7; margin-bottom:4px;">MISJE DO ODBLOKOWANIA FINAŁU:</div>
            {status_icon(st.session_state.quest_done)} Quest + Voucher<br>
            {status_icon(st.session_state.chase_won)} Pościg z SAPD (4:0)<br>
            {status_icon(st.session_state.mine_done)} Nocka na Kopalni (2000 kg)<br>
            {status_icon(st.session_state.quiz_done)} Quiz „Kto to powiedział?”
        </div>
        <div style="margin-top:10px; padding-top:10px; border-top:1px solid rgba(157,78,221,0.25);">
            <div style="font-size:0.72rem; color:#a99bc7; margin-bottom:4px;">GARAŻ &amp; LORE:</div>
            <span class="pill">🚗 Golf</span>
            <span class="pill">🏎️ Infek</span>
            <span class="pill">🚙 Sultan</span>
            <span class="pill">🏠 Domek LV</span>
            <span class="pill">🌾 „Na pole!”</span>
            <span class="pill">💐 Fioletowe lilie</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.admin_mode:
        st.caption("🛠️ Aktywny tryb podglądu Aleksji (wszystko otwarte)")

    if st.button("🚪 Wyloguj / Resetuj"):
        reset_all_state()
        st.rerun()

# ==========================================
# NAGŁÓWEK GŁÓWNY
# ==========================================
st.title("🚗 PRPG: 4-Year Anniversary Hub")
st.caption("Patch: Comeback as hell (4 lata od Racing Clubu • 2 lata AFK) | Dla: **(173) Arizona** | Od: **Aleksji**")

def tab_label(name, unlocked):
    return name if unlocked else f"🔒 {name}"

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "🎮 Quest",
    tab_label("Pościg 4:0", st.session_state.quest_done),
    tab_label("Kopalnia 2t", st.session_state.quest_done),
    tab_label("Kto to powiedział?", st.session_state.quest_done),
    tab_label("Mood & Gastro", st.session_state.quest_done),
    tab_label("Playlista", st.session_state.quest_done),
    tab_label("Nasze Lore", st.session_state.chase_won),
    tab_label("Wiadomość", all_done),
])

def show_locked_box(reason):
    st.markdown(f"""
    <div class="locked-card">
        <div style="font-size:2rem; margin-bottom:8px;">🔒</div>
        <h4 style="margin:0 0 8px 0; color:#e0aaff;">Sekcja zablokowana</h4>
        <p style="margin:0;">{reason}</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 1: QUEST + VOUCHERY STRICTE PRPG
# ==========================================
with tab1:
    progress = min(st.session_state.step / 4, 1.0)
    st.progress(progress)

    if st.session_state.step == 0:
        st.markdown("""
        <div class="card">
        <h4>🎂 Dzisiaj mijają dokładnie 4 lata!</h4>
        Od Racing Clubu na PRPG, przez 2 lata kompletnego AFK, aż po wielkie „comeback as hell” i wspólne noce na serwerze.<br><br>
        Zanim odblokujesz gry, archiwa i rocznicowy prezent, przejdź krótki quest startowy. Zero ścian tekstu, żeby głowa nie rozbolała :3
        </div>
        """, unsafe_allow_html=True)
        if st.button("🚀 Odpal rocznicową weryfikację"):
            st.session_state.step = 1
            st.rerun()

    elif st.session_state.step == 1:
        st.subheader("Etap 1/4: Początki & Rutyna na PRPG")
        st.write("4 lata temu na linii startu Racing Clubu, a dzisiaj na serwerze. Co robi (173) Arizona po zalogowaniu?")
        if st.button("⛏️ Kopie 2–4 tony żelaza na kopce („AHH SMELTINGGG hiec putniczy”), zanim MTA wywali crasha"):
            st.session_state.step = 2
            st.rerun()
        if st.button("🚓 Robi pościg z SAPD (które przez 4 lata myślało, że jest chłopem) i wbija 3:0"):
            st.session_state.step = 2
            st.rerun()
        if st.button("☕ Pisze „zamoczyć stopy w kawie jak zawsze???” i jedzie zbierać gziby przed pracą"):
            st.session_state.step = 2
            st.rerun()

    elif st.session_state.step == 2:
        st.subheader("Etap 2/4: Comeback & Królowa Szos")
        st.write("Mijają 2 lata przerwy. Wracasz z tekstem „there's no pątą”, a chwilę później stoję godzinę lawetą rozjebana na słupie. Co się dzieje?")
        if st.button("🚤 Odpowiadam „ja mam go nadal”, a laweta stoi na słupie, bo Ci kurwa odpisuję na DC XD"):
            st.session_state.step = 3
            st.rerun()
        if st.button("🚙 W tym czasie Ty lecisz bokiem Sultanem i gasisz .kwiatu: „prawie = widziałam cie = uważam”"):
            st.session_state.step = 3
            st.rerun()

    elif st.session_state.step == 3:
        st.subheader("Etap 3/4: Prywatność & Serwerowe Zoo")
        st.write("Nie chcesz pobierać podejrzanych apek do 2FA pod kalendarz adwentowy, a w międzyczasie Bebek spami „myszko nie pisz tak be”. Reakcja?")
        if st.button("🔐 Aleksja siada w kod na 3h i pisze Ci własny „Arizona's Authenticator” (lepszy od Tigera Bonzo)"):
            st.session_state.step = 4
            st.rerun()
        if st.button("🤬 Jazda z oblechem (Owenosik mode), a potem „idź spać głupku, bo się zajebiesz” o 2:40 w nocy"):
            st.session_state.step = 4
            st.rerun()

    elif st.session_state.step == 4:
        st.markdown("""
        <div class="card">
        <h3>🎉 Quest rocznicowy ukończony w 100%</h3>
        Wybierz i wygeneruj swój voucher na PRPG poniżej, żeby odblokować <b>Pościg 4:0</b>, <b>Kopalnię</b>, <b>Quiz</b>, <b>Mood &amp; Gastro</b> i <b>Playlistę</b>!
        </div>
        """, unsafe_allow_html=True)

        voucher = st.radio(
            "Dostępne vouchery na Project RPG:",
            [
                "🏎️ Lekcja driftu moim nowym autem na przecho / strefie LV (Ty mnie uczysz latać bokiem, bo nie umiem, a ja staram się nie skasować żadnej latarni)",
                "🚓 Wspólny pościg z SAPD o 4:0 (Ty za kółkiem jak szef, ja na prawym jako DJ z NFS i nie dotykam kierownicy)",
                "🚚 Konwój lawetami na górze LV (Ty prowadzisz bezbłędnie z przodu, a ja z tyłu obiecuję nie stanąć rozjebana na słupie odpisując Ci na DC)",
                "⛏️ Nocka na kopalni + prywatna obstawa (Ty kopiesz swoje tony żelaza do pieca, a ja stoję przed wejściem i pilnuję)",
                "📸 Sesja Twoich furek (Infek / Sultan / Stallion) + dedykowana grafika / awatar zrobiony specjalnie dla Ciebie"
            ]
        )

        custom_note = st.text_input(
            "Dopisek własny (opcjonalnie – np. kiedy odbieramy albo jakie auto bierzemy):",
            value=st.session_state.voucher_note,
            placeholder="np. po robocie o 22, bez zamulania na słupie XD"
        )

        if st.button("🎁 Generuj kartę vouchera i odblokuj gry"):
            st.session_state.selected_voucher = voucher
            st.session_state.voucher_note = custom_note.strip()
            st.session_state.quest_done = True
            st.balloons()
            st.rerun()

        if st.session_state.selected_voucher:
            code_id = f"#PRPG-4Y-{abs(hash(st.session_state.selected_voucher)) % 9000 + 1000}"
            note_html = f"<br><b>Dopisek:</b> <i>{st.session_state.voucher_note}</i>" if st.session_state.voucher_note else ""
            st.markdown(f"""
            <div class="voucher-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="color:#c77dff; font-weight:700; letter-spacing:1px;">OFICJALNY VOUCHER • 4 LATA PRPG</span>
                    <span style="background:#3c096c; padding:3px 10px; border-radius:20px; font-size:0.8rem;">{code_id}</span>
                </div>
                <h4 style="margin-top:12px; color:#ffffff;">{st.session_state.selected_voucher}</h4>
                <p style="margin-bottom:0; color:#d8cce8; font-size:0.9rem;">
                    <b>Właściciel:</b> (173) Arizona &nbsp;|&nbsp; <b>Realizacja:</b> Project RPG (MTA){note_html}<br>
                    <i>Zrób screena tej karty i rzuć na DC, kiedy odpalamy akcję 🙂‍↔️ (Nowe zakładki są już odblokowane na górze!)</i>
                </p>
            </div>
            """, unsafe_allow_html=True)

        if st.button("🔄 Przejdź quest jeszcze raz"):
            st.session_state.step = 0
            st.session_state.selected_voucher = None
            st.rerun()

# ==========================================
# ZAKŁADKA 2: GRA TAKTYCZNA POŚCIG 4:0 + KLIP
# ==========================================
CHASE_EVENTS = [
    {
        "title": "🚙 .kwiatu na prawym pasie",
        "desc": "Dostajesz /pm: 'uwazaj tym sultanikiem trohu'. Odpisujesz 'prawie = widziałam cie = uważam', a z tyłu już wyje SAPD!",
        "tag": "auto"
    },
    {
        "title": "📸 Blokada przed Siedzibą Firmy",
        "desc": "Mustwiny rozstawiły kolczatki przy zjeździe w LV. Ja krzyczę z fotela pasażera, ale nie dotykam kierownicy!",
        "tag": "block"
    },
    {
        "title": "🥔 Ziemniakowe MTA ma laga",
        "desc": "FPS-y właśnie chrupnęły ('UHHH UHHH IM GONNA DIEE') tuż przed ostrym zakrętem w Las Venturas!",
        "tag": "lag"
    },
    {
        "title": "🤢 Bebek spami na /pm",
        "desc": "W trakcie ucieczki wyskakuje wiadomość: 'myszko nie pisz tak be'. Trzeba cisnąć gaz, żeby uciec od tego krindżu!",
        "tag": "auto"
    },
    {
        "title": "⛽ Kontrolka rezerwy",
        "desc": "Paliwo leci w dół, a po prawej stronie mija nas stacja paliw z napisem: 'Przed odłożeniem węża wyłoncz ponpe!'",
        "tag": "fuel"
    },
    {
        "title": "🔊 Refren z NFS Most Wanted",
        "desc": "Puszczam z prawego fotela 'Blinded in Chains' na pełną, aż samo dociska pedał gazu do podłogi.",
        "tag": "music"
    },
    {
        "title": "🛴 Brokuł na Kukirinie!",
        "desc": "Na środek drogi wjeżdża brokuł na elektrycznej hulajnodze („HEJTUJESZ KUKURINA”). Trzeba go ominąć albo zgarnąć jak w GTA!",
        "tag": "block"
    },
    {
        "title": "📢 Mirek_BeBeton na /g",
        "desc": "Mirek pyta na czacie: 'gdzie masz odwalacza arizone'. SAPD depcze nam po piętach, ale dzisiaj wbijamy 4:0!",
        "tag": "auto"
    },
]

def apply_chase_move(move_type):
    ev = CHASE_EVENTS[st.session_state.chase_event_idx]
    turn = st.session_state.chase_turn

    if move_type == "nitro":
        dist_gain = random.randint(22, 30)
        fuel_loss = random.randint(14, 19)
        hp_loss = random.randint(12, 22) if ev["tag"] in ["lag", "block"] else random.randint(3, 10)
        st.session_state.chase_dist += dist_gain
        st.session_state.chase_fuel -= fuel_loss
        st.session_state.chase_hp -= hp_loss
        st.session_state.chase_stars = min(5, st.session_state.chase_stars + 1)
        st.session_state.chase_log.append(
            f"<b>Tura {turn} (Nitro):</b> Odjazd +{dist_gain}% | Paliwo -{fuel_loss}% | Auto -{hp_loss}%"
        )

    elif move_type == "drift":
        if ev["tag"] == "lag" and random.random() < 0.35:
            dist_gain = random.randint(8, 14)
            hp_loss = random.randint(18, 28)
            st.session_state.chase_dist += dist_gain
            st.session_state.chase_fuel -= 9
            st.session_state.chase_hp -= hp_loss
            st.session_state.chase_log.append(
                f"<b>Tura {turn} (Drift):</b> Lag MTA na łuku! Zahaczyłaś krawężnik (-{hp_loss}% auta), ale uciekasz +{dist_gain}%."
            )
        else:
            dist_gain = random.randint(18, 26)
            fuel_loss = random.randint(8, 12)
            hp_loss = random.randint(0, 6)
            st.session_state.chase_dist += dist_gain
            st.session_state.chase_fuel -= fuel_loss
            st.session_state.chase_hp -= hp_loss
            st.session_state.chase_log.append(
                f"<b>Tura {turn} (Drift):</b> Czysto bokiem w zaułek! Dystans +{dist_gain}% | Paliwo -{fuel_loss}%"
            )

    elif move_type == "pitstop":
        fuel_gain = random.randint(34, 45)
        dist_loss = random.randint(14, 22)
        hp_gain = 10
        st.session_state.chase_fuel = min(100, st.session_state.chase_fuel + fuel_gain)
        st.session_state.chase_dist -= dist_loss
        st.session_state.chase_hp = min(100, st.session_state.chase_hp + hp_gain)
        st.session_state.chase_log.append(
            f"<b>Tura {turn} (Stacja):</b> Tankowanie („wyłoncz ponpe!”) +{fuel_gain}% paliwa, SAPD lekko dogoniło (-{dist_loss}% dystansu)."
        )

    st.session_state.chase_dist = max(0, min(100, st.session_state.chase_dist))
    st.session_state.chase_fuel = max(0, min(100, st.session_state.chase_fuel))
    st.session_state.chase_hp = max(0, min(100, st.session_state.chase_hp))

    if st.session_state.chase_dist >= 100:
        st.session_state.chase_outcome = "win"
        if not st.session_state.chase_won:
            st.session_state.sapd_wins = 4
        else:
            st.session_state.sapd_wins += 1
        st.session_state.chase_won = True
    elif st.session_state.chase_hp <= 0:
        st.session_state.chase_outcome = "crash"
    elif st.session_state.chase_fuel <= 0:
        st.session_state.chase_outcome = "empty"
    elif st.session_state.chase_dist <= 0:
        st.session_state.chase_outcome = "busted"
    else:
        st.session_state.chase_turn += 1
        next_indices = [i for i in range(len(CHASE_EVENTS)) if i != st.session_state.chase_event_idx]
        st.session_state.chase_event_idx = random.choice(next_indices)

with tab2:
    if not st.session_state.quest_done:
        show_locked_box("Najpierw przejdź zakładkę <b>🎮 Quest</b> i wygeneruj swój voucher!")
    else:
        st.subheader("🚓 Pościg w LV: Walka o 4:0 z SAPD")

        if not st.session_state.chase_active:
            st.markdown("""
            <div class="hud-box">
                <h4 style="margin-top:0; color:#e0aaff;">Zasady pościgu (Ty za kółkiem, ja nie dotykam kierownicy)</h4>
                Wyjeżdżamy z przecho LV z resztką paliwa (<b>40%</b>), za nami syreny SAPD, a ja z prawego fotela puszczam muzę.<br>
                Dobij dystans ucieczki do <b>100%</b>, żeby wbić <b>4:0</b> i odblokować <b>Archiwum Skilla</b> oraz <b>Nasze Lore</b>!<br><br>
                <span class="pill">🔥 Nitro: duży odjazd, zjada paliwo</span>
                <span class="pill">🛞 Drift: Twój skill bokiem, mało paliwa</span>
                <span class="pill">⛽ Stacja: tankowanie, ale SAPD goni</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🚨 Odpal silnik i ruszaj"):
                reset_chase_state()
                st.session_state.chase_active = True
                st.session_state.chase_event_idx = random.randint(0, len(CHASE_EVENTS) - 1)
                st.rerun()
        else:
            stars_str = "★ " * st.session_state.chase_stars + "☆ " * (5 - st.session_state.chase_stars)
            fuel_color = "bar-fill-green" if st.session_state.chase_fuel > 40 else ("bar-fill-amber" if st.session_state.chase_fuel > 20 else "bar-fill-red")
            hp_color = "bar-fill-green" if st.session_state.chase_hp > 50 else ("bar-fill-amber" if st.session_state.chase_hp > 25 else "bar-fill-red")

            st.markdown(f"""
            <div class="hud-box">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <span style="font-weight:700; color:#c77dff;">TURA {st.session_state.chase_turn} • (173) ARIZONA • LV</span>
                    <span style="color:#fcbf49; font-weight:700; letter-spacing:2px;">{stars_str}</span>
                </div>
                <div style="font-size:0.85rem;">
                    <div style="display:flex; justify-content:space-between;"><span>🏁 Dystans do zgubienia SAPD</span><span><b>{st.session_state.chase_dist}%</b></span></div>
                    <div class="bar-wrap"><div class="bar-fill-purple" style="width:{st.session_state.chase_dist}%;"></div></div>
                    <div style="display:flex; justify-content:space-between;"><span>⛽ Paliwo w baku</span><span><b>{st.session_state.chase_fuel}%</b></span></div>
                    <div class="bar-wrap"><div class="{fuel_color}" style="width:{st.session_state.chase_fuel}%;"></div></div>
                    <div style="display:flex; justify-content:space-between;"><span>🔧 Stan auta</span><span><b>{st.session_state.chase_hp}%</b></span></div>
                    <div class="bar-wrap"><div class="{hp_color}" style="width:{st.session_state.chase_hp}%;"></div></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.session_state.chase_outcome is None:
                ev = CHASE_EVENTS[st.session_state.chase_event_idx]
                st.markdown(f"""
                <div class="card">
                    <h4 style="margin-top:0;">{ev['title']}</h4>
                    <p style="margin-bottom:0;">{ev['desc']}</p>
                </div>
                """, unsafe_allow_html=True)

                c1, c2, c3 = st.columns(3)
                with c1:
                    if st.button("🔥 Nitro (+dystans)"):
                        apply_chase_move("nitro")
                        st.rerun()
                with c2:
                    if st.button("🛞 Drift w zaułek"):
                        apply_chase_move("drift")
                        st.rerun()
                with c3:
                    if st.button("⛽ Pit-stop (+paliwo)"):
                        apply_chase_move("pitstop")
                        st.rerun()

            else:
                if st.session_state.chase_outcome == "win":
                    st.balloons()
                    st.success(f"🏆 ZGUBIONE! WYNIK: {st.session_state.sapd_wins} : 0! Odblokowałaś Archiwum Skilla poniżej oraz zakładkę ⏳ Nasze Lore!")
                elif st.session_state.chase_outcome == "crash":
                    st.error("💥 DACHOWANIE ARTYSTYCZNE! Salto koło siedziby firmy – spróbuj jeszcze raz, żeby wbić 4:0 XD")
                elif st.session_state.chase_outcome == "empty":
                    st.warning("⛽ PUSTY BAK! Zgasło w środku LV – następnym razem pit-stop wcześniej XD")
                elif st.session_state.chase_outcome == "busted":
                    st.warning("🚓 ZABLOKOWANE! Wjechały w 4 radiowozy – spróbuj jeszcze raz, żeby zgarnąć 4:0!")

                if st.button("🔁 Zagraj jeszcze raz"):
                    reset_chase_state()
                    st.session_state.chase_active = True
                    st.session_state.chase_event_idx = random.randint(0, len(CHASE_EVENTS) - 1)
                    st.rerun()

            if st.session_state.chase_log:
                with st.expander("📋 Log pościgu", expanded=True):
                    for line in reversed(st.session_state.chase_log[-4:]):
                        st.markdown(f"<div style='font-size:0.88rem; margin-bottom:4px;'>• {line}</div>", unsafe_allow_html=True)

        st.divider()
        if not st.session_state.chase_won:
            show_locked_box("🎥 <b>Archiwum Skilla Jazdy</b> odblokuje się dopiero po wygraniu pościgu z SAPD (4:0)!")
        else:
            video_candidates = ["skill_jazdy.mp4", "clip.mp4", "Clip.mp4", "nagranie.mp4"]
            found_video = next((f for f in video_candidates if os.path.exists(f)), None)
            if found_video:
                st.subheader("🎥 Archiwum Skilla Jazdy (LV, okolice Siedziby Firmy)")
                st.caption("Dowód rzeczowy, że nawet wywrotka w Twoim wykonaniu ma 10/10 za styl XD")
                st.video(found_video)
            else:
                st.info("🎥 Archiwum Skilla odblokowane! (Dodaj plik `skill_jazdy.mp4` do repozytorium GitHub obok `app.py`, żeby odtworzyć klip).")

# ==========================================
# ZAKŁADKA 3: MINI-GRA NOCKA NA KOPALNI (0 -> 2000 KG)
# ==========================================
MINE_CHATS = [
    "Aleksja przed wejściem: Stoję na czatach, nikt Cię tu nie zaczepi. Kop spokojnie :3",
    "Aleksja na DC: Halo, żyjesz tam w tym szybie? Bo znowu zamuliłam na lawecie pod słupem XD",
    "Aleksja: Jak dobijesz do 2 ton, to daj znać – lecimy do pieca hutniczego („AHH SMELTINGGG hiec putniczy”)!",
    "Aleksja: Uwaga na ziemniaka, bo jak Ci wywali crasha przy 1900 kg po 8h sesji, to się załamiemy XD",
    "Aleksja: Pamiętaj, żeby odpocząć chwilę jak energia spadnie – bez zajeżdżania się.",
    "Kopalnia LV: Znowu 40/60 miedzi do żelaza – kopka na 2 lvl to scam, ale nie poddajemy się XD",
]

with tab3:
    if not st.session_state.quest_done:
        show_locked_box("Najpierw przejdź zakładkę <b>🎮 Quest</b> i wygeneruj swój voucher!")
    else:
        st.subheader("⛏️ Nocka na Kopalni LV (0 → 2000 kg)")

        kg_pct = min(100, int((st.session_state.mine_kg / 2000) * 100))
        e_color = "bar-fill-green" if st.session_state.mine_energy > 45 else ("bar-fill-amber" if st.session_state.mine_energy > 20 else "bar-fill-red")
        m_color = "bar-fill-green" if st.session_state.mine_mta > 45 else ("bar-fill-amber" if st.session_state.mine_mta > 20 else "bar-fill-red")

        st.markdown(f"""
        <div class="hud-box">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                <span style="font-weight:700; color:#c77dff;">KOPALNIA LV • PIEC HUTNICZY</span>
                <span style="color:#e0aaff; font-weight:700;">{st.session_state.mine_kg} / 2000 kg</span>
            </div>
            <div style="font-size:0.85rem;">
                <div style="display:flex; justify-content:space-between;"><span>🪨 Wykopane żelazo (na nasz domek za 800k)</span><span><b>{kg_pct}%</b></span></div>
                <div class="bar-wrap"><div class="bar-fill-purple" style="width:{kg_pct}%;"></div></div>
                <div style="display:flex; justify-content:space-between;"><span>⚡ Energia po robocie</span><span><b>{st.session_state.mine_energy}%</b></span></div>
                <div class="bar-wrap"><div class="{e_color}" style="width:{st.session_state.mine_energy}%;"></div></div>
                <div style="display:flex; justify-content:space-between;"><span>🥔 Stabilność MTA na ziemniaku</span><span><b>{st.session_state.mine_mta}%</b></span></div>
                <div class="bar-wrap"><div class="{m_color}" style="width:{st.session_state.mine_mta}%;"></div></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f'<div class="card">💬 {st.session_state.mine_msg}</div>', unsafe_allow_html=True)

        if st.session_state.mine_crashed:
            st.error("💥 CRASH MTA! Ziemniak nie wytrzymał presji („UHHH UHHH IM GONNA DIEE”).")
            if st.button("🔄 Odpal MTA ponownie"):
                reset_mine_state()
                st.rerun()
        elif st.session_state.mine_round_won:
            st.success("🔥 AHH SMELTINGGG! 2000 kg w piecu hutniczym! Nocka na kopalni zaliczona – kasa na domek rośnie!")
            if st.button("🔁 Pokop jeszcze raz dla relaksu"):
                reset_mine_state()
                st.rerun()
        else:
            mc1, mc2, mc3 = st.columns(3)
            with mc1:
                if st.button("⛏️ Kop spokojnie (+300 kg)"):
                    if st.session_state.mine_energy < 15:
                        st.session_state.mine_msg = "Za mało energii! Wypij kawę albo weź przerwę na DC."
                    else:
                        gain = random.randint(250, 350)
                        st.session_state.mine_kg = min(2000, st.session_state.mine_kg + gain)
                        st.session_state.mine_energy = max(0, st.session_state.mine_energy - random.randint(14, 20))
                        st.session_state.mine_mta = max(0, st.session_state.mine_mta - random.randint(10, 18))
                        st.session_state.mine_msg = f"Wykopano +{gain} kg! " + random.choice(MINE_CHATS)
                        if st.session_state.mine_kg >= 2000:
                            st.session_state.mine_done = True
                            st.session_state.mine_round_won = True
                            st.balloons()
                        elif st.session_state.mine_mta <= 10 and random.random() < 0.5:
                            st.session_state.mine_crashed = True
                    st.rerun()
            with mc2:
                if st.button("🔥 Pełna żyła (+550 kg)"):
                    if st.session_state.mine_energy < 25:
                        st.session_state.mine_msg = "Nie masz siły walić kilofem na pełnej – łyknij kawy!"
                    else:
                        gain = random.randint(480, 620)
                        st.session_state.mine_kg = min(2000, st.session_state.mine_kg + gain)
                        st.session_state.mine_energy = max(0, st.session_state.mine_energy - random.randint(24, 32))
                        st.session_state.mine_mta = max(0, st.session_state.mine_mta - random.randint(25, 35))
                        st.session_state.mine_msg = f"Gruba żyła (+{gain} kg), ale wentylator w ziemniaku wyje!"
                        if st.session_state.mine_kg >= 2000:
                            st.session_state.mine_done = True
                            st.session_state.mine_round_won = True
                            st.balloons()
                        elif st.session_state.mine_mta <= 15:
                            st.session_state.mine_crashed = True
                    st.rerun()
            with mc3:
                if st.button("☕ Przerwa + restart FPS"):
                    st.session_state.mine_energy = min(100, st.session_state.mine_energy + 35)
                    st.session_state.mine_mta = min(100, st.session_state.mine_mta + 40)
                    st.session_state.mine_msg = random.choice([
                        "Kawa zaliczona (nie rozlana jak u Oksanki – 'u nas to rodzinne :333'), FPS-y wróciły!",
                        "Chwila oddechu przed wejściem do szybu. Możesz kopać dalej :3"
                    ])
                    st.rerun()

# ==========================================
# ZAKŁADKA 4: QUIZ „KTO TO POWIEDZIAŁ?”
# ==========================================
QUIZ_QUESTIONS = [
    {"quote": "„zamoczyć stopy w kawie jak zawsze???”", "author": "Ty (Arizona)"},
    {"quote": "„myszko nie pisz tak be”", "author": "Bebek"},
    {"quote": "„OLMA otblkuj, psycha nie psychuje”", "author": "KiszonyOgur"},
    {"quote": "„klei to Ci sie morda od spermy cwelu”", "author": "Ja (Aleksja)"},
    {"quote": "„uwazaj tym sultanikiem trohu”", "author": ".kwiatu"},
    {"quote": "„prawie = widziałam cie = uważam”", "author": "Ty (Arizona)"},
    {"quote": "„Bo Ci kurwa odpisuję XD” (o staniu lawetą na słupie)", "author": "Ja (Aleksja)"},
    {"quote": "„blik na 10k w ratach i będzie odblokowany na 5 minut okok”", "author": "Ty (Arizona)"},
    {"quote": "„gdzie masz odwalacza arizone”", "author": "Serwerowe zoo"},
    {"quote": "„Kurde drifterzy!” (bez powodu na środku drogi)", "author": "Serwerowe zoo"},
    {"quote": "„ja mam go nadal......” (o pontonie pod domem)", "author": "Ja (Aleksja)"},
    {"quote": "„Marysiu.. ja ci nie mówie jak masz żurek doprawiać bo ci ufam..”", "author": "Ty (Arizona)"},
]
QUIZ_AUTHORS = ["Ja (Aleksja)", "Ty (Arizona)", "Bebek", "KiszonyOgur", ".kwiatu", "Serwerowe zoo"]

with tab4:
    if not st.session_state.quest_done:
        show_locked_box("Najpierw przejdź zakładkę <b>🎮 Quest</b> i wygeneruj swój voucher!")
    else:
        st.subheader("🗣️ Quiz: Kto to powiedział?")
        st.write("Traf **5 razy**, żeby odhaczyć to zadanie i zbliżyć się do odblokowania finałowej wiadomości:")

        score = st.session_state.quiz_score
        st.progress(min(score / 5, 1.0))
        st.caption(f"Wynik w tej rundzie: **{score} / 5**")

        if st.session_state.quiz_feedback:
            kind, msg = st.session_state.quiz_feedback
            if kind == "ok":
                st.success(msg)
            else:
                st.error(msg)

        if st.session_state.quiz_round_won:
            st.success("🎉 5/5 zaliczone! Znasz nasz czat i serwerowe zoo na pamięć XD")
            if st.button("🔁 Zagraj w quiz od nowa"):
                st.session_state.quiz_idx = random.randint(0, len(QUIZ_QUESTIONS) - 1)
                st.session_state.quiz_score = 0
                st.session_state.quiz_feedback = None
                st.session_state.quiz_round_won = False
                st.rerun()
        else:
            q = QUIZ_QUESTIONS[st.session_state.quiz_idx % len(QUIZ_QUESTIONS)]
            st.markdown(f"""
            <div class="card">
                <div style="font-size:0.8rem; color:#c77dff; margin-bottom:6px;">CYTAT #{st.session_state.quiz_score + 1}</div>
                <h4 style="margin:0;">{q['quote']}</h4>
            </div>
            """, unsafe_allow_html=True)

            cols = st.columns(3)
            for idx, author_name in enumerate(QUIZ_AUTHORS):
                with cols[idx % 3]:
                    if st.button(author_name, key=f"quiz_btn_{st.session_state.quiz_idx}_{idx}"):
                        if author_name == q["author"]:
                            st.session_state.quiz_score += 1
                            st.session_state.quiz_idx += 1
                            if st.session_state.quiz_score >= 5:
                                st.session_state.quiz_done = True
                                st.session_state.quiz_round_won = True
                                st.session_state.quiz_feedback = ("ok", "Dobrze! 5/5 wbite – zadanie zaliczone 💜")
                                st.balloons()
                            else:
                                st.session_state.quiz_feedback = ("ok", f"Trafione! To był(a): {q['author']}")
                        else:
                            st.session_state.quiz_feedback = ("err", "Pudło XD Spróbuj jeszcze raz!")
                        st.rerun()

# ==========================================
# ZAKŁADKA 5: MOOD CHECK, PLAN & GASTRO SURVIVAL
# ==========================================
GASTRO_RELIEFS = [
    "🐟 <b>Klient:</b> „Czy fish &amp; chips to kurczak?” (pod spodem napisane ŁUPACZ W CIEŚCIE) → <i>Głęboki wdech, uśmiech Pani Menadżer, w myślach wysyłasz go Golfem na księżyc.</i>",
    "⏰ <b>Godzina 20:59 (zamykacie o 21):</b> „EE TO PANI POCZEKA AŻ ZJEMY” → <i>Oby mu burger stanął w gardle, a wiking z grilla popatrzył na niego tym swoim spojrzeniem XD</i>",
    "☕ <b>Oksanka rozlała kawę, za chwilę Ty swoją:</b> „wyglądu na to że u nas to rodzinne :333” → <i>+100 do chęci życia, odwołujesz wizytę w Obi po linkę.</i>",
    "🍲 <b>Marysia marudzi o faktury i zamówienia:</b> „Marysiu... ja ci nie mówię jak masz żurek doprawiać, bo ci ufam.” → <i>Natychmiastowa cisza i szacunek na kuchni.</i>",
    "📞 <b>Szef dzwoni znienacka:</b> „Towarzyszko, jak będziecie na lokalu to wyślijcie stany, spasiba!” → <i>Na początku śmieszyło, ale w końcu wracasz do domu na chill.</i>",
    "🎄 <b>Składanie playlisty na salę:</b> Wrzucasz <i>Mongolian Jingle Bells</i> jako easter egg pomiędzy świąteczne jojczenie i patrzysz, kto pierwszy ogarnie.",
    "🚁 <b>Plan awaryjny po 30-stce:</b> Rzucasz to wszystko, zostajesz operatorką śmigłowca wojskowego (ja macham drzwiami), albo lecimy Golfem na księżyc!",
]

with tab5:
    if not st.session_state.quest_done:
        show_locked_box("Najpierw przejdź zakładkę <b>🎮 Quest</b> i wygeneruj swój voucher!")
    else:
        st.subheader("🔋 Mood Check po robocie / kopce")
        energia = st.slider("Ile masz dzisiaj baterii?", 0, 100, 50)

        if energia < 30:
            mood_msg = "🪫 <b>Tryb regeneracji (0–29%):</b> Zero wysiłku. Koc-tortilla (kitty purrito), telefon w kąt i pełny chill."
            pool = [
                "🛌 <b>Tryb Purrito</b> – zawijasz się w koc-tortillę, ja nie spamuję za mocno, po prostu sobie odpoczywasz.",
                "🍺 <b>Garage cytrynowy + zero ludzi</b> – wyciszasz powiadomienia od szefa, Bebka i KiszonyOgura.",
                "📺 <b>Odmóżdżenie</b> – luźna posiadówka przy Grzegorzu Bobrku na YT, zero presji na cokolwiek."
            ]
        elif energia <= 70:
            mood_msg = "⚡ <b>Tryb chill (30–70%):</b> Idealnie na spokojną gierkę, kopkę albo wymianę nutek."
            pool = [
                "⛏️ <b>Szybka kopka / przetapianie żelaza</b> – Ty kopiesz swoje 2t na nasz domek za 800k, a ja stoję przed wejściem i pilnuję.",
                "🎵 <b>Wymiana nut z NFS i metalu</b> – wrzucamy po 3 kawałki i sprawdzamy, co najlepiej masuje mózg.",
                "🚤 <b>Rejs moim pątą pod przecho łódek</b> – sprzedaż rybek i chill na wodzie (bo pątą nadal istnieje!)."
            ]
        else:
            mood_msg = "🔥 <b>Tryb Full Power (71–100%):</b> Pora pouczyć mnie driftu albo zrobić dym na PRPG!"
            pool = [
                "🏎️ <b>Szkoła driftu moim nowym autem</b> – Ty mnie uczysz latać bokiem na LV, a ja próbuję nie owinąć się o pierwszą latarnię.",
                "🚚 <b>Konwój lawetami na PRPG</b> – Ty prowadzisz jak szef, ja z tyłu staram się nie zawisnąć na słupie odpisując Ci na DC.",
                "🚓 <b>Prowokacja SAPD + skoki z Mount Chiliad</b> – wbijamy 4:0 i robimy siarę na /g jak za starych czasów."
            ]

        st.markdown(f'<div class="card">{mood_msg}</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🎰 Plan na dziś")
            all_activities = pool + [
                "🧠 <b>Infinite IQ Talk</b> – gadamy o głupotach („meow” -> „meow back”), przy których czas spierdala 10x szybciej.",
                "📸 <b>Sesja furek + grafika</b> – ustawiamy Twoje auta w LV, robię Ci z tego foty albo nowy awatar."
            ]
            if st.button("🎲 Losuj aktywność pod humor"):
                with st.spinner("Losowanie..."):
                    time.sleep(0.25)
                st.session_state.last_roll = random.choice(all_activities)

            if st.session_state.last_roll:
                st.markdown(f'<div class="card">{st.session_state.last_roll}</div>', unsafe_allow_html=True)

        with c2:
            st.subheader("🚨 Gastro Antystres")
            if st.button("💥 Wkurwili mnie w robocie!"):
                st.session_state.last_gastro_relief = random.choice(GASTRO_RELIEFS)

            if st.session_state.last_gastro_relief:
                st.markdown(f'<div class="card">{st.session_state.last_gastro_relief}</div>', unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 6: NASZE WRZUTKI
# ==========================================
with tab6:
    if not st.session_state.quest_done:
        show_locked_box("Najpierw przejdź zakładkę <b>🎮 Quest</b> i wygeneruj swój voucher!")
    else:
        st.subheader("🎧 Nasze wrzutki (YT / YT Music)")
        st.write("Kawałki, które się przewijały przez ostatnie tygodnie – od klasyków z NFS po nocne wrzutki:")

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
            "Mongolian Jingle Bells (easter egg na salę)": "https://www.youtube.com/watch?v=pXcEZlLJF0g",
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
        <b>🤡 Bonus (dla koneserów):</b><br>
        • <a href="https://www.youtube.com/watch?v=nEIPedZCEFE" target="_blank">JP THE WAVY – Neo Gal Wop</a><br>
        • <a href="https://www.youtube.com/watch?v=pXcEZlLJF0g" target="_blank">Mongolian Jingle Bells</a><br>
        • <a href="https://www.youtube.com/watch?v=cfmLOU4O6Vg" target="_blank">DJ jebany śmieć (Major Suchodolski remix)</a>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# ZAKŁADKA 7: NASZE LORE & 4-YEAR PATCH NOTES
# ==========================================
with tab7:
    if not st.session_state.chase_won:
        show_locked_box("Ta zakładka odblokuje się dopiero wtedy, kiedy <b>wygrasz pościg z SAPD (4:0)</b> w zakładce Pościg!")
    else:
        st.subheader("🎂 4 Lata Znajomości & Wielki Comeback")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown('<div class="stat-box"><h2>4 Lata</h2><p>Od Racing Clubu na PRPG</p></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="stat-box"><h2>{days_since} dni</h2><p>Od „comeback as hell” (14.11)</p></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="stat-box"><h2>~{hours_since} h</h2><p>Nowego rozdziału razem</p></div>', unsafe_allow_html=True)

        st.write("")
        st.subheader("📜 Patch Notes: 4-Year Edition")
        st.markdown("""
        <div class="patch-item">
            <b>v1.0 — 4 lata temu (Racing Club na PRPG):</b><br>
            Ty na linii startu, a ja tam stałam specjalnie dla Ciebie. Typ z SAPD przez 4 lata myślał, że jesteś chłopem, a w serwerowych bindach narodziło się legendarne „a za ślimaka w dupe?” XD
        </div>
        <div class="patch-item">
            <b>v2.0 — 2 lata przerwy (AFK Mode):</b><br>
            Życie się powywracało u obu po swojemu, zero kontaktu przez dwa lata, ale stary ponton (pątą) dalej stał pod moim domem.
        </div>
        <div class="patch-item">
            <b>v3.0 — 14.11 (Patch: „Comeback as hell”):</b><br>
            Jedno „comeback as hell” i znowu gadanie do 2–3 w nocy. Roztopiony lodowiec, laweta na słupie, Arizona's Authenticator zakodowany w 3h, fioletowe lilie i rozwalanie obleśnych typów na serwerze.
        </div>
        <div class="patch-item">
            <b>v4.0 — Teraz (4. rocznica + Domek w LV):</b><br>
            4:0 z SAPD, wspólne licytowanie domku za 800k, kosiarki, kopka i spokojna głowa bez presji. I oby tak dalej!
        </div>
        """, unsafe_allow_html=True)

        st.subheader("📊 Statystyki w skrócie")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="stat-box"><h3>3h Kodu</h3><p>Własne 2FA „Arizona\'s Authenticator”</p></div>', unsafe_allow_html=True)
            st.write("")
            st.markdown(f'<div class="stat-box"><h3>{st.session_state.sapd_wins} : 0</h3><p>Twój wynik ucieczek przed SAPD</p></div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="stat-box"><h3>800k</h3><p>Offka na nasz domek w LV</p></div>', unsafe_allow_html=True)
            st.write("")
            st.markdown('<div class="stat-box"><h3>+2 IQ</h3><p>Przewagi razem nad panem doktorem psychologii</p></div>', unsafe_allow_html=True)

        st.write("")
        if st.button("🗣️ Wylosuj nasz moment / inside joke"):
            quotes = [
                "„(173) Arizona: zamoczyć stopy w kawie jak zawsze???” | „<< [100] Bebek: myszko nie pisz tak be”",
                "„>> [128] Owenosik: klei to Ci sie morda od spermy cwelu” (obrona honoru na /pm XD)",
                "„OLMA otblkuj... psycha nie psychuje” – KiszonyOgur (blik na 10k w ratach)",
                "„There's no pątą” – „Ja mam go nadal...”",
                "Ty: „Btw czemu lawetą stałaś rozjebana na słupie?” | Ja: „Bo Ci kurwa odpisuję XD”",
                "„Prawie = widziałam cie = uważam.” (i .kwiatu: „aha to sori”)",
                "„Jeden typ z SAPD przez 4 lata myślał, że chłopem jestem XD”",
                "„Przed odłożeniem węża wyłoncz ponpe!”",
                "„Idź spać głupku, bo się zajebiesz” – powiedziały obie o 2:40 w nocy.",
                "„Na dwór!” – „Na pole kurwa! No to jestem wieśniak, ezez.”",
                "„Po 30-stce lecimy Golfem na księżyc albo na śmigłowiec – Ty pilotujesz, ja macham drzwiami.”",
                "„Jak na 165 cm i brak jajodzwonów to i tak idealnie wklejasz się w moje standardy XD”",
                "„Aa... sanepik? JAKI SANEPIK?!”",
                "„Nienawidzę 'haha', wolę Twoje 'xD'.”",
                "„Pobrałam od Ciebie program, który wykrywało jako niebezpieczny – lepszy haker od Tigera Bonzo.”",
                "„Wyglądu na to że u nas to rodzinne :333” – Oksanka po rozlaniu drugiej kawy.",
                "„Marysiu... ja ci nie mówię jak masz żurek doprawiać, bo ci ufam.”",
                "„Glany na śnieg <333” i taktyczny breakdance na zamarzniętym schodku przed klatką.",
            ]
            st.session_state.last_quote = random.choice(quotes)

        if st.session_state.last_quote:
            st.info(st.session_state.last_quote)

# ==========================================
# ZAKŁADKA 8: UKRYTA WIADOMOŚĆ NA KŁÓDKĘ
# ==========================================
with tab8:
    if not all_done:
        show_locked_box(
            f"Ukończone zadania: <b>{done_count} / 4</b>.<br>"
            "Zaliczenie <b>Questa</b>, wygranie <b>Pościgu 4:0</b>, wykopanie <b>2000 kg na Kopalni</b> "
            "oraz trafienie <b>5/5 w Quizie</b> odblokuje finałową kłódkę!"
        )
    else:
        st.subheader("🔒 Bez presji")
        st.write("Nie będzie żadnej ściany tekstu, żeby Cię głowa nie rozbolała :3 Otwórz jak będziesz mieć nastrój.")

        secret_key = st.text_input(
            "🔑 Podaj hasło (podpowiedź: jakie kwiaty w końcu przypięłyśmy na DC jako ulubione?):",
            type="password",
            placeholder="wpisz tutaj..."
        )

        accepted_keys = {
            "lilie",
            "lilia",
            "fioletowe lilie",
            "fioletowa lilia",
            "azjatyckie lilie",
            "azjatycka lilia",
            "azjatycka fioletowa",
            "azjatycka fioletowa lilia",
            "białe lilie",
            "biała lilia",
            "lilie azjatyckie",
        }

        if secret_key:
            if secret_key.strip().lower() in accepted_keys:
                st.success("🔓 Odblokowano!")
                st.markdown("""
                <div class="card">
                Hej Arizona,<br><br>
                W zasadzie to nie umiem w krótkie formy, ale dla Ciebie się postaram XD<br>
                Dzisiaj mijają 4 lata, odkąd się znamy – i mimo że przez 2 z nich nie miałyśmy kontaktu, to ten powrót jest jedną z najlepszych rzeczy, jakie się ostatnio wydarzyły.<br><br>
                Wiesz, że zazwyczaj trzymam ludzi na dystans i mam wyjebane, ale przy Tobie po prostu mam spokój w głowie i mogę być sobą.
                Dzięki za wszystkie rozmowy do rana, wspólne lawety, pościgi, zaufanie i za to, że nie uciekasz, jak czasem za bardzo overthinkuję.<br><br>
                Step by step, bez żadnej presji – mega się cieszę, że jesteś. 💜<br><br>
                <b>— Aleksja</b>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("Nie to słowo – podpowiedź: azjatycka fioletowa... 😉")
