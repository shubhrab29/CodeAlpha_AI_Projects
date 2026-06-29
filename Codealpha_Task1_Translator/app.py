import streamlit as st
from deep_translator import GoogleTranslator

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- CSS ----------------
st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}

.stApp{
    background-color:#F5F7FA;
}

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:700;
    color:#0F172A;
}

.subtitle{
    text-align:center;
    color:#64748B;
    font-size:18px;
    margin-bottom:25px;
}

section[data-testid="stSidebar"]{
    background:#EAF2FF;
}

section[data-testid="stSidebar"] *{
    color:#0F172A !important;
}

.stButton > button{
    width:100%;
    height:48px;
    border-radius:10px;
    border:none;
    background:#2563EB;
    color:white;
    font-weight:600;
}

.stButton > button:hover{
    background:#1D4ED8;
    color:white;
}

.history-card{
    background:#FFFFFF;
    color:#0F172A;
    padding:12px;
    border-radius:12px;
    margin-bottom:10px;
    border:1px solid #D1D5DB;
    box-shadow:0px 2px 8px rgba(0,0,0,0.08);
}

.footer{
    text-align:center;
    color:#64748B;
    margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.header("Translator Info")

    st.info(
        "Translate text instantly between multiple languages."
    )

    st.subheader("Languages Supported")
    st.write("10+")

    st.subheader("Features")

    st.write("⚡ Fast Translation")
    st.write("🌎 Multiple Languages")
    st.write("🎯 Accurate Results")
    st.write("🤖 AI Powered")

    st.divider()

    st.caption("Developed by Shubhra")

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-title">
🌍 AI Language Translator
</div>

<div class="subtitle">
Translate text seamlessly across multiple languages
</div>
""", unsafe_allow_html=True)

# ---------------- LANGUAGES ----------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Russian": "ru",
    "Arabic": "ar",
    "Korean": "ko"
}

# ---------------- MAIN LAYOUT ----------------
main_col, history_col = st.columns([4,2])

# ================= MAIN TRANSLATOR =================
with main_col:

    c1, c2, c3 = st.columns([5,1,5])

    with c1:
        source_lang = st.selectbox(
            "Source Language",
            list(languages.keys())
        )

    with c2:
        st.markdown("<br>", unsafe_allow_html=True)
        swap = st.button("⇄")

    with c3:
        target_lang = st.selectbox(
            "Target Language",
            list(languages.keys()),
            index=1
        )

    if swap:
        source_lang, target_lang = target_lang, source_lang

    text = st.text_area(
        "Enter Text",
        height=100,
        placeholder="Type your text here..."
    )

    st.caption(f"Characters: {len(text)}")

    if st.button("Translate"):

        if text.strip():

            try:

                translated = GoogleTranslator(
                    source=languages[source_lang],
                    target=languages[target_lang]
                ).translate(text)

                st.success("Translation completed successfully")

                st.text_area(
                    "Translated Text",
                    translated,
                    height=100
                )

                st.session_state.history.append(
    {
        "source": source_lang,
        "target": target_lang
    }
)

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Please enter text first.")

# ================= HISTORY PANEL =================
with history_col:
    st.markdown(
    "<h5 style='color:#64748B; margin-bottom:10px;'>🕒 History</h5>",
    unsafe_allow_html=True
)

    if len(st.session_state.history) == 0:
        st.info("No translations yet")

    else:

        history_text = ""

        for item in reversed(st.session_state.history[-10:]):
            history_text += f"• {item['source']} → {item['target']}<br>"

        st.markdown(
    f"""
    <div style="
        background:white;
        padding:18px;
        border-radius:14px;
        border:1px solid #E5E7EB;
        min-height:180px;
        color:#334155;
        font-size:14px;
        line-height:1.8;
        box-shadow:0px 2px 6px rgba(0,0,0,0.05);
    ">
    {history_text}
    </div>
    """,
    unsafe_allow_html=True
)
# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
Powered by Python • Streamlit • Deep Translator
</div>
""", unsafe_allow_html=True)