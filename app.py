# app.py
import os
import streamlit as st
import streamlit.components.v1 as components
import re

# ----------------------------------------------------
# 1. PAGE SETUP & CONFIGURATION
# ----------------------------------------------------
default_icon = "🟢"
local_icon = "logo.png"
page_icon = local_icon if os.path.exists(local_icon) else default_icon
st.set_page_config(
    page_title="Movie Goo",
    page_icon=page_icon,
    layout="centered"
)

# -- Language support -----------------------------------------------------
# language codes: en (English), hi (Hindi), ml (Malayalam), ta (Tamil)
LANG_NAMES = {"en": "English", "hi": "हिन्दी", "ml": "മലയാളം", "ta": "தமிழ்"}

translations = {
    "welcome_title": {"en": "Welcome to Movie Goo", "hi": "मूवी गू में आपका स्वागत है", "ml": "മൂവി ഗൂിലേക്ക് സ്വാഗതം", "ta": "மூவி கூவிற்கு வரவேற்பு"},
    "welcome_sub": {"en": "The perfect movie companion", "hi": "सही मूवी साथी", "ml": "പരിപൂര്‍ണ്ണ സിനിമ സുഹൃത്ത്", "ta": "சரியான திரைப்பட தோழன்"},
    "welcome_prompt": {"en": "Ready to find the perfect movie to get stuck in tonight?", "hi": "क्या आप आज रात के लिए एक परफेक्ट मूवी ढूंढने के लिए तैयार हैं?", "ml": "ഇന്നരാത്രി കാണാന്‍ ഏറ്റവും അനുയോജ്യമായ സിനിമ കണ്ടെത്താന്‍ തയാറോ?", "ta": "இன்றைய இரவுக்கான சிறந்த படத்தை கண்டுபிடிக்க தயாரா?"},
    "start_button": {"en": "Start Finding 🎬", "hi": "शुरू करें 🎬", "ml": "ആരംഭിക്കുക 🎬", "ta": "தேடுவதை தொடங்கு 🎬"},
    "favorites": {"en": "Favorites", "hi": "पसंदीदा", "ml": "ഫേവറിറ്റ്സ്", "ta": "பிடித்தவை"},
    "browse_title": {"en": "Browse Movie Goo", "hi": "मूवी गू ब्राउज़ करें", "ml": "മൂവി ഗൂ ബ്രൗസ് ചെയ്യുക", "ta": "மூவி கூவை உலாவுங்கள்"},
    "browse_sub": {"en": "Pick a genre and era", "hi": "एक शैली और युग चुनें", "ml": "ഒരു വിഭാഗവും കാലഘട്ടവും തിരഞ്ഞെടുക്കുക", "ta": "ஒரு வகையையும் காலத்தையும் தேர்வு செய்க"},
    "select_genre": {"en": "Select a genre:", "hi": "शैली चुनें:", "ml": "ഒരു വിഭാഗം തിരഞ്ഞെടുക്കുക:", "ta": "ஒரு வகையை தேர்ந்தெடுக்கவும்:"},
    "choose_era": {"en": "Choose the movie era:", "hi": "युग चुनें:", "ml": "കാലഘട്ടം തിരഞ്ഞെടുക്കുക:", "ta": "திரைப்பட காலத்தை தேர்ந்தெடுக்கவும்:"},
    "back": {"en": "⬅️ Back", "hi": "⬅️ वापस", "ml": "⬅️ തിരികെ", "ta": "⬅️ முந்தைய"},
    "dispense": {"en": "Dispense Movie Goo! 🧪", "hi": "मूवी गू दें! 🧪", "ml": "മൂവി ഗൂ വിതരണം ചെയ്യുക! 🧪", "ta": "மூவி கூ வழங்குங்கள்! 🧪"},
    "recommend_title": {"en": "Your Recommendation", "hi": "आपकी सिफारिश", "ml": "നിങ്ങളുടെ ശുപാര്‍ശ", "ta": "உங்கள் பரிந்துரை"},
    "poster_heading": {"en": "Poster", "hi": "पोस्टर", "ml": "പോസ്റ്റര്‍", "ta": "போஸ்டர்"},
    "no_poster": {"en": "No poster available.", "hi": "कोई पोस्टर उपलब्ध नहीं है।", "ml": "പോസ്റ്റർ ലഭ്യമല്ല.", "ta": "போஸ்டர் கிடைக்கவில்லை."},
    "open_on_youtube": {"en": "Open on YouTube", "hi": "YouTube पर खोलें", "ml": "YouTube-ൽ തുറക്കുക", "ta": "YouTube-ல் திறக்கவும்"},
    "save_fav": {"en": "Save to Favorites ♥", "hi": "पसंद में जोड़ें ♥", "ml": "ഫൈവറൈറ്റിലേക്ക് സംരക്ഷിക്കുക ♥", "ta": "பிடித்தவைகளில் சேமிக்க ♥"},
    "saved": {"en": "Saved to favorites", "hi": "पसंद में जोड़ा गया", "ml": "ഫേവറിറ്റിലേക്ക് സംരക്ഷിച്ചു", "ta": "பிடித்தவைகளில் சேமிக்கப்பட்டது"},
    "already_fav": {"en": "Already in favorites", "hi": "पहले से पसंद में है", "ml": "ഇതിനകം ഫേവറിറ്റിൽ ആണ്", "ta": "ஏற்கனவே பிடித்தவர்களில் உள்ளது"},
    "reset": {"en": "Reset / Choose Another 🔄", "hi": "रीसेट / दूसरा चुनें 🔄", "ml": "റീസെറ്റ് / മറ്റൊന്ന് തിരഞ്ഞെടുക്കുക 🔄", "ta": "மீட்டமைக்க / வேறொன்றை தேர்வு செய்க 🔄"},
    "back_to_welcome": {"en": "Back to Welcome ◀️", "hi": "स्वागत पर वापस ◀️", "ml": "സ്വാഗതത്തിലേക്ക് തിരികെ ◀️", "ta": "வரவேற்பிற்கு திரும்பு ◀️"},
    "your_favs": {"en": "Your Favorites", "hi": "आपकी पसंदीदा", "ml": "നിങ്ങളുടെ ഫേവറിറ്റുകൾ", "ta": "உங்கள் பிடித்தவை"},
    "debug_info": {"en": "Debug poster/trailer info", "hi": "पोस्टर/ट्रेलर जानकारी डीबग करें", "ml": "പോസ്റ്റർ/ട്രെയ്ലർ വിവരങ്ങൾ ഡീബഗ് ചെയ്യുക", "ta": "போஸ்டர்/ட்ரெய்லர் தகவலை டீபக் செய்யவும்"}
}

def t(key):
    lang_code = st.session_state.get("lang", "en")
    return translations.get(key, {}).get(lang_code, translations.get(key, {}).get("en", key))

# default language selection in sidebar
if "lang" not in st.session_state:
    st.session_state.lang = "en"
st.session_state.lang = st.sidebar.selectbox("Language", options=["en", "hi", "ml", "ta"], format_func=lambda c: LANG_NAMES.get(c, c), index=["en","hi","ml","ta"].index(st.session_state.lang))
# Custom Gooey Styling
st.markdown("""
    <style>
    .goo-title {
        font-size: 3rem !important;
        font-weight: 800;
        color: #2ecc71;
        text-align: center;
        margin-bottom: 5px;
    }
    .goo-subtitle {
        font-size: 1.3rem;
        color: #7f8c8d;
        text-align: center;
        margin-bottom: 30px;
    }
    .page-box {
        background-color: #1e1e1e;
        padding: 30px;
        border-radius: 15px;
        border: 2px solid #2ecc71;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# 2. MOVIE GOO DATABASE 
# ----------------------------------------------------
# Maps: [Genre] -> [Era] -> {"name": "Movie Name", "trailer": "YouTube URL", "poster": "filename (optional)"}
movie_db = {
    "Sci-Fi": {
        "Old": {"name": "Blade Runner (1982)", "trailer": "https://www.youtube.com/watch?v=gCcx85zbxz4", "poster": "blade_runner_poster.png"},
        "New": {"name": "Interstellar (2014)", "trailer": "https://www.youtube.com/watch?v=zSWdZVtXT7E", "poster": "interstellar_poster.png"},
        "Brand New": {"name": "Dune: Part Two (2024)", "trailer": "https://www.youtube.com/watch?v=Way9Dexny3w", "poster": "dune_part_two_poster.png"}
    },
    "Fantasy": {
        "Old": {"name": "The NeverEnding Story (1984)", "trailer": "https://www.youtube.com/watch?v=UeFni9mY60E", "poster": "the_never_ending_story_poster.png"},
        "New": {"name": "The Lord of the Rings: The Fellowship of the Ring (2001)", "trailer": "https://www.youtube.com/watch?v=V75dMMBU2tc", "poster": "lotr_fellowship_poster.png"},
        "Brand New": {"name": "Dungeons & Dragons: Honor Among Thieves (2023)", "trailer": "https://www.youtube.com/watch?v=IiMinixSX8s", "poster": "dungeons_and_dragons_honor_among_thieves_poster.png"}
    },
    "Thrillers": {
        "Old": {"name": "The Silence of the Lambs (1991)", "trailer": "https://www.youtube.com/watch?v=W6Mm8Sbe__o", "poster": "the_silence_of_the_lambs_poster.png"},
        "New": {"name": "Shutter Island (2010)", "trailer": "https://www.youtube.com/watch?v=5iaYLCip5Qk", "poster": "shutter_island_poster.png"},
        "Brand New": {"name": "Glass Onion: A Knives Out Mystery (2022)", "trailer": "https://www.youtube.com/watch?v=gj5ibYSz8C0", "poster": "glass_onion_poster.png"}
    },
    "Horrors": {
        "Old": {"name": "The Shining (1980)", "trailer": "https://www.youtube.com/watch?v=S014oGg7-Uo", "poster": "the_shining_poster.png"},
        "New": {"name": "The Conjuring (2013)", "trailer": "https://www.youtube.com/watch?v=k10ETZ42q5o", "poster": "the_conjuring_poster.png"},
        "Brand New": {"name": "M3GAN (2022)", "trailer": "https://www.youtube.com/watch?v=BRb4U99OU80", "poster": "m3gan_poster.png"}
    },
    "Romance": {
        "Old": {"name": "Before Sunrise (1995)", "trailer": "https://www.youtube.com/watch?v=25v7N34_6qg", "poster": "before_sunrise_poster.png"},
        "New": {"name": "About Time (2013)", "trailer": "https://www.youtube.com/watch?v=T7A810duHvw", "poster": "about_time_poster.png"},
        "Brand New": {"name": "Anyone But You (2023)", "trailer": "https://www.youtube.com/watch?v=UTD3X49mXoA", "poster": "anyone_but_you_poster.png"}
    }
}

# Regional language movies: language -> genre -> era -> {name, trailer, poster}
regional_db = {
    "Hindi": {
        "Drama": {
            "Old": {"name": "Sholay (1975)", "trailer": "https://www.youtube.com/watch?v=fefaxq2nXoE", "poster": "sholay_poster.png"},
            "New": {"name": "3 Idiots (2009)", "trailer": "https://www.youtube.com/watch?v=K0eDlFX9GMc", "poster": "3idiots_poster.png"},
            "Brand New": {"name": "Gulabo Sitabo (2020)", "trailer": "https://www.youtube.com/watch?v=o0qeQ_yHqtA", "poster": "gulabo_sitabo_poster.png"}
        },
        "Action": {
            "Old": {"name": "Zanjeer (1973)", "trailer": "https://www.youtube.com/watch?v=8gzGPj32_S4", "poster": "zanjeer_poster.png"},
            "New": {"name": "Dhoom (2004)", "trailer": "https://www.youtube.com/watch?v=F3Ii35hqs_U", "poster": "dhoom_poster.png"},
            "Brand New": {"name": "War (2019)", "trailer": "https://www.youtube.com/watch?v=tQ0mzXRk-oM", "poster": "war_poster.png"}
        }
    },
    "Malayalam": {
        "Drama": {
            "Old": {"name": "Manichitrathazhu (1993)", "trailer": "https://www.youtube.com/watch?v=5peTNRAj8ZA", "poster": "manichitrathazhu_poster.png"},
            "New": {"name": "Drishyam (2013)", "trailer": "https://www.youtube.com/watch?v=eMASubc1y_k", "poster": "drishyam_poster.png"},
            "Brand New": {"name": "Kumbalangi Nights (2019)", "trailer": "https://www.youtube.com/watch?v=3P4BFBSafF0", "poster": "kumbalangi_nights_poster.png"}
        },
        "Thriller": {
            "Old": {"name": "New Delhi (1987)", "trailer": "https://www.youtube.com/watch?v=vYOlWEz0UDE", "poster": "new_delhi_poster.png"},
            "New": {"name": "Mumbai Police (2013)", "trailer": "https://www.youtube.com/watch?v=sSIAppMePws", "poster": "mumbai_police_poster.png"},
            "Brand New": {"name": "Take Off (2017)", "trailer": "https://www.youtube.com/watch?v=vzYSKjxtKNg", "poster": "take_off_poster.png"}
        }
    },
    "Tamil": {
        "Drama": {
            "Old": {"name": "Nayakan (1987)", "trailer": "https://www.youtube.com/watch?v=1S6YkmYvgi8", "poster": "nayakan_poster.png"},
            "New": {"name": "Kaakkaa Muttai (2014)", "trailer": "https://www.youtube.com/watch?v=bm6RCZgptkU", "poster": "kaakkaa_muttai_poster.png"},
            "Brand New": {"name": "Jai Bhim (2021)", "trailer": "https://www.youtube.com/watch?v=Gc6dEDnL8JA", "poster": "jai_bhim_poster.png"}
        },
        "Action": {
            "Old": {"name": "Veera (1994)", "trailer": "https://www.youtube.com/watch?v=J5qj4sTQIq0", "poster": "veera_poster.png"},
            "New": {"name": "Ghilli (2004)", "trailer": "https://www.youtube.com/watch?v=EtJXEmW_XNM", "poster": "ghilli_poster.png"},
            "Brand New": {"name": "Master (2021)", "trailer": "https://www.youtube.com/watch?v=UTiXQcrLlv4", "poster": "master_poster.png"}
        }
    }
}

# ----------------------------------------------------
# 3. SESSION STATE (Page Management)
# ----------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "selected_genre" not in st.session_state:
    st.session_state.selected_genre = None
if "selected_era" not in st.session_state:
    st.session_state.selected_era = None
if "favorites" not in st.session_state:
    st.session_state.favorites = []
if "selected_language" not in st.session_state:
    st.session_state.selected_language = None

# Helper functions to change pages
def go_to_page(page_name):
    st.session_state.page = page_name
    st.rerun()

# ----------------------------------------------------
# PAGE 1: WELCOME
# ----------------------------------------------------
if st.session_state.page == "welcome":
    st.markdown(f'<p class="goo-title">🟢 {t("welcome_title")}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="goo-subtitle">{t("welcome_sub")}</p>', unsafe_allow_html=True)

    st.write(t("welcome_prompt"))
    # Show logo if a local file exists
    if os.path.exists("logo.png"):
        st.image("logo.png", width=120)
    cols = st.columns([3,1])
    with cols[0]:
        if st.button(t("start_button"), use_container_width=True):
            go_to_page("browse")
    with cols[1]:
        if st.session_state.favorites:
            if st.button(f"♥ {len(st.session_state.favorites)} {t('favorites')}", use_container_width=True):
                # quick jump to show last favorite as recommendation
                last = st.session_state.favorites[-1]
                st.session_state.selected_genre = last.get("genre")
                st.session_state.selected_era = last.get("era")
                go_to_page("recommendation")
    # regional languages entry
    with cols[1]:
        if st.button("Regional Languages", use_container_width=True):
            go_to_page("regional")

# ----------------------------------------------------
# PAGE 2: BROWSE (Genre + Era on single page)
# ----------------------------------------------------
elif st.session_state.page == "browse":
    st.markdown(f'<p class="goo-title">🟢 {t("browse_title")}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="goo-subtitle">{t("browse_sub")}</p>', unsafe_allow_html=True)

    genre = st.radio(
        t("select_genre"),
        options=list(movie_db.keys()),
        index=0
    )

    era = st.select_slider(
        t("choose_era"),
        options=["Old", "New", "Brand New"]
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button(t("back"), use_container_width=True):
            go_to_page("welcome")
    with col2:
        if st.button(t("dispense"), use_container_width=True):
            st.session_state.selected_genre = genre
            st.session_state.selected_era = era
            go_to_page("recommendation")

# ----------------------------------------------------
# PAGE: REGIONAL LANGUAGES
# ----------------------------------------------------
elif st.session_state.page == "regional":
    st.markdown(f'<p class="goo-title">🟢 Regional Movies</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="goo-subtitle">Select a language and era</p>', unsafe_allow_html=True)

    lang = st.radio("Select language:", options=["Hindi", "Malayalam", "Tamil"], index=0)
    # genres available for selected language
    lang_genres = list(regional_db.get(lang, {}).keys())
    if not lang_genres:
        st.error("No genres available for this language.")
        if st.button(t("back")):
            go_to_page("welcome")
        st.stop()
    genre_r = st.radio("Select genre:", options=lang_genres, index=0)
    era_r = st.select_slider("Choose the movie era:", options=["Old", "New", "Brand New"])

    c1, c2 = st.columns(2)
    with c1:
        if st.button(t("back"), use_container_width=True):
            go_to_page("welcome")
    with c2:
        if st.button("Show Recommendation", use_container_width=True):
            st.session_state.selected_language = lang
            st.session_state.selected_genre = genre_r
            st.session_state.selected_era = era_r
            go_to_page("recommendation")

# ----------------------------------------------------
# PAGE 4: RECOMMENDATION & TRAILER
# ----------------------------------------------------
elif st.session_state.page == "recommendation":
    st.balloons()
    
    genre = st.session_state.selected_genre
    era = st.session_state.selected_era
    lang = st.session_state.selected_language
    
    # Fetch recommendation from our database (genre or regional)
    if lang:
        # regional lookup requires genre
        reg_genre = st.session_state.selected_genre
        movie_info = regional_db.get(lang, {}).get(reg_genre, {}).get(era)
        # set display genre for subtitle
        genre = reg_genre
    else:
        movie_info = movie_db[genre][era]
    
    if not movie_info:
        st.error("No movie found for the selected options.")
        if st.button(t("back_to_welcome")):
            go_to_page("welcome")
        st.stop()
    
    st.markdown(f'<p class="goo-title">🍿 {t("recommend_title")}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="goo-subtitle">{t("recommend_title")}: {genre} ({era})</p>', unsafe_allow_html=True)

    st.info(f"✨ **{t('recommend_title')}: {movie_info['name']}** ✨")

    st.write(f"### {t('poster_heading')}")
    poster = movie_info.get("poster") or ""
    trailer = movie_info.get("trailer", "")

    # Try local poster first: posters/<slug>.(png|jpg|jpeg|webp)
    name = movie_info.get("name", "movie")
    slug = re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_').lower()
    local_candidates = [f"posters/{slug}.png", f"posters/{slug}.jpg", f"posters/{slug}.jpeg", f"posters/{slug}.webp", f"{slug}.png", f"{slug}.jpg"]
    poster_local = None
    for p in local_candidates:
        if os.path.exists(p):
            poster_local = p
            break

    # If no local poster, use YouTube thumbnail if trailer is a YouTube link
    vid = None
    if "youtube.com/watch" in trailer and "v=" in trailer:
        vid = trailer.split("v=")[-1].split("&")[0]
    elif "youtu.be/" in trailer:
        vid = trailer.split("youtu.be/")[-1].split("?")[0]

    poster_url = None
    if not poster_local and vid:
        poster_url = f"https://img.youtube.com/vi/{vid}/hqdefault.jpg"

    # Display poster (clickable to open trailer)
    if poster_local:
        components.html(f'<a href="{trailer}" target="_blank"><img src="{poster_local}" style="width:100%; max-width:640px;"/></a>', height=460)
    elif poster_url:
        components.html(f'<a href="{trailer}" target="_blank"><img src="{poster_url}" style="width:100%; max-width:640px;"/></a>', height=460)
    else:
        st.markdown(t('no_poster'))

    # Always provide a direct open button
    if trailer:
        components.html(f"""
            <button onclick="window.open('{trailer}', '_blank')" style="padding:8px 12px; font-size:14px;">{t('open_on_youtube')}</button>
        """, height=50)

    # Debug info to help diagnose
    with st.expander("Debug poster/trailer info"):
        st.write({"name": name, "slug": slug, "poster_local": poster_local, "poster_url": poster_url, "trailer": trailer})
    
    st.markdown("---")
    cols = st.columns(3)
    with cols[0]:
        if st.button("Save to Favorites ♥", use_container_width=True):
            fav = {"genre": genre, "era": era, "name": movie_info["name"], "trailer": movie_info["trailer"]}
            # avoid duplicates
            if not any(f.get("name") == fav["name"] for f in st.session_state.favorites):
                st.session_state.favorites.append(fav)
                st.success("Saved to favorites")
            else:
                st.info("Already in favorites")
    with cols[1]:
        if st.button("Reset / Choose Another 🔄", use_container_width=True):
            st.session_state.selected_genre = None
            st.session_state.selected_era = None
            go_to_page("browse")
    with cols[2]:
        if st.button("Back to Welcome ◀️", use_container_width=True):
            go_to_page("welcome")

    if st.session_state.favorites:
        st.markdown("---")
        st.markdown("### Your Favorites")
        for i, f in enumerate(reversed(st.session_state.favorites[-5:]), start=1):
            st.write(f"{i}. **{f['name']}** — {f['genre']} ({f['era']})")