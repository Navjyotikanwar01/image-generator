import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import urllib.parse
import time

 
st.set_page_config(
    page_title="IMAGIX · AI Generator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --bg:      #070709;
    --surface: #0f0f14;
    --border:  #1e1e2a;
    --accent:  #c8ff00;
    --accent2: #ff6b35;
    --text:    #e8e8f0;
    --muted:   #55556a;
    --glow:    rgba(200,255,0,0.18);
}

html, body, [class*="css"], .stApp {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(rgba(200,255,0,0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(200,255,0,0.025) 1px, transparent 1px);
    background-size: 60px 60px;
    pointer-events: none;
    z-index: 0;
}

#MainMenu, footer, header, .stDeployButton { display: none !important; }
.block-container { padding: 0 2.5rem 4rem !important; max-width: 1300px !important; }

.hero {
    padding: 3.5rem 0 2.5rem;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.5rem;
}
.hero-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--accent);
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}
.hero-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(4.5rem, 9vw, 8rem);
    line-height: 0.88;
    color: var(--text);
    margin: 0;
}
.hero-title span { color: var(--accent); text-shadow: 0 0 50px var(--glow); }
.hero-sub {
    color: var(--muted);
    font-size: 0.88rem;
    margin-top: 0.8rem;
    font-weight: 300;
    letter-spacing: 0.04em;
}
.hero-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    background: rgba(200,255,0,0.07);
    border: 1px solid rgba(200,255,0,0.18);
    color: var(--accent);
    padding: 0.45rem 1rem;
    border-radius: 2rem;
    letter-spacing: 0.12em;
}

.stTextArea textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.97rem !important;
    padding: 1rem 1.1rem !important;
    resize: none !important;
}
.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(200,255,0,0.07) !important;
}
.stTextInput input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
}
.stTextInput input:focus {
    border-color: var(--accent2) !important;
    box-shadow: 0 0 0 3px rgba(255,107,53,0.07) !important;
}
.stSelectbox > div > div {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
}
.stNumberInput input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
}
label, .stTextArea label, .stTextInput label, .stSelectbox label, .stNumberInput label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.62rem !important;
    color: var(--muted) !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
}

div.stButton > button {
    width: 100% !important;
    background: var(--accent) !important;
    color: #070709 !important;
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 1.5rem !important;
    letter-spacing: 0.12em !important;
    border: none !important;
    padding: 0.85rem 2rem !important;
    border-radius: 10px !important;
    transition: all 0.18s !important;
    box-shadow: 0 0 35px rgba(200,255,0,0.18) !important;
}
div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 0 55px rgba(200,255,0,0.32) !important;
}

div.stDownloadButton > button {
    width: 100% !important;
    background: transparent !important;
    color: var(--accent) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.76rem !important;
    border: 1px solid rgba(200,255,0,0.28) !important;
    border-radius: 10px !important;
    padding: 0.65rem !important;
    letter-spacing: 0.1em !important;
    transition: all 0.18s !important;
}
div.stDownloadButton > button:hover {
    background: rgba(200,255,0,0.07) !important;
    border-color: var(--accent) !important;
}

.result-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.2rem;
    box-shadow: 0 0 70px rgba(200,255,0,0.05), 0 25px 70px rgba(0,0,0,0.5);
}
.result-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 0.9rem;
    padding-top: 0.9rem;
    border-top: 1px solid var(--border);
}
.result-meta span {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    color: var(--muted);
    letter-spacing: 0.1em;
}
.model-tag {
    background: rgba(200,255,0,0.07);
    border: 1px solid rgba(200,255,0,0.15);
    color: var(--accent) !important;
    padding: 0.18rem 0.6rem;
    border-radius: 4px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem !important;
    letter-spacing: 0.1em;
}

.tips-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 10px;
    padding: 1.1rem 1.3rem;
    margin-top: 1.4rem;
}
.tips-card h4 {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    color: var(--accent);
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin: 0 0 0.7rem;
}
.tips-card p {
    font-size: 0.82rem;
    color: var(--muted);
    line-height: 1.8;
    margin: 0;
}
.tips-card code {
    font-family: 'JetBrains Mono', monospace;
    background: rgba(200,255,0,0.06);
    color: var(--accent);
    padding: 0.1rem 0.35rem;
    border-radius: 3px;
    font-size: 0.74rem;
}

.empty-state {
    height: 440px;
    background: var(--surface);
    border: 1px dashed var(--border);
    border-radius: 14px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: #22222e;
    text-align: center;
}
.empty-icon {
    font-size: 3.5rem;
    opacity: 0.25;
    margin-bottom: 1rem;
    display: block;
}
.empty-label {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.1rem;
    letter-spacing: 0.2em;
    color: #22222e;
}

.section-header {
    display: flex;
    align-items: center;
    gap: 0.9rem;
    margin: 3rem 0 1.5rem;
    padding-bottom: 0.9rem;
    border-bottom: 1px solid var(--border);
}
.section-header h3 {
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 1.7rem !important;
    letter-spacing: 0.08em;
    color: var(--text) !important;
    margin: 0 !important;
}
.count-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--muted);
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    letter-spacing: 0.1em;
}

.hist-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
    transition: all 0.2s;
    margin-bottom: 0.5rem;
}
.hist-card:hover {
    border-color: rgba(200,255,0,0.2);
    box-shadow: 0 0 25px rgba(200,255,0,0.05);
    transform: translateY(-3px);
}
.hist-label {
    padding: 0.55rem 0.75rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem;
    color: var(--muted);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    border-top: 1px solid var(--border);
    letter-spacing: 0.04em;
}

[data-testid="column"] { padding: 0 0.6rem !important; }
hr { border-color: var(--border) !important; }
.stAlert {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div>
        <div class="hero-tag">⚡ Text to Image &nbsp;·&nbsp; Free &nbsp;·&nbsp; No API Key Required</div>
        <div class="hero-title">IMA<span>GIX</span></div>
        <p class="hero-sub">Describe anything. Watch it come alive.</p>
    </div>
    <div><span class="hero-badge">POWERED BY POLLINATIONS.AI</span></div>
</div>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "last_img" not in st.session_state:
    st.session_state.last_img = None
if "last_meta" not in st.session_state:
    st.session_state.last_meta = {}

# ── Two-column layout ─────────────────────────────────────────────────────────
left, right = st.columns([1.05, 1], gap="large")

with left:
    prompt = st.text_area(
        "Prompt",
        placeholder="A lone astronaut on a red desert planet, dust storm approaching, cinematic lighting, 4k, highly detailed...",
        height=140,
    )
    negative = st.text_input(
        "Negative prompt — what to exclude",
        placeholder="blurry, low quality, watermark, text, distorted faces, noise",
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        model = st.selectbox("Model", ["flux", "flux-realism", "flux-anime", "flux-3d", "turbo"])
    with c2:
        width = st.selectbox("Width px", [512, 768, 1024], index=0)
    with c3:
        height_val = st.selectbox("Height px", [512, 768, 1024], index=0)

    seed = st.number_input("Seed  (0 = random)", min_value=0, max_value=99999, value=0)

    generate_btn = st.button("⚡  GENERATE IMAGE")

    st.markdown("""
    <div class="tips-card">
        <h4>💡 Prompt Tips</h4>
        <p>
            Quality: <code>4k</code> · <code>detailed</code> · <code>sharp focus</code> · <code>cinematic</code><br>
            Lighting: <code>golden hour</code> · <code>neon lights</code> · <code>soft natural light</code><br>
            Style: <code>oil painting</code> · <code>watercolor</code> · <code>photorealistic</code> · <code>concept art</code><br>
            Best models → <code>flux-realism</code> for photos · <code>flux-anime</code> for art
        </p>
    </div>
    """, unsafe_allow_html=True)

# ── Generator function ────────────────────────────────────────────────────────
def generate_image(prompt, negative, width, height, model, seed):
    
    full_prompt = prompt
    if negative:
        full_prompt += f". Avoid: {negative}"
    encoded = urllib.parse.quote(full_prompt)
    seed_param = f"&seed={seed}" if seed != 0 else ""
    url = (
        f"https://image.pollinations.ai/prompt/{encoded}"
        f"?width={width}&height={height}&model={model}"
        f"&nologo=true{seed_param}"
    )

    # Retry up to 3 times
    for attempt in range(3):
        response = requests.get(url, timeout=60)
        if response.status_code == 429:
            wait = (attempt + 1) * 5   # wait 5s, 10s, 15s
            time.sleep(wait)
            continue
        response.raise_for_status()
        return Image.open(BytesIO(response.content)), url

    raise Exception("Too many requests. Please wait a moment and try again.")

# ── Right column: result ──────────────────────────────────────────────────────
with right:
    if generate_btn:
        if not prompt.strip():
            st.warning("⚠️  Please enter a prompt first.")
        else:
            with st.spinner("Generating your image..."):
                try:
                    img, url = generate_image(prompt, negative, width, height_val, model, seed)
                    st.session_state.last_img = img
                    st.session_state.last_meta = {
                        "prompt": prompt,
                        "model": model,
                        "size": f"{width}×{height_val}",
                        "ts": time.strftime("%H:%M:%S"),
                    }
                    st.session_state.history.insert(0, {"prompt": prompt, "img": img, "model": model})
                    if len(st.session_state.history) > 8:
                        st.session_state.history.pop()
                except Exception as e:
                    st.error(f"Generation failed: {e}")

    if st.session_state.last_img:
        img  = st.session_state.last_img
        meta = st.session_state.last_meta
        st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
        st.image(img, use_container_width=True)
        st.markdown(f"""
        <div class="result-meta">
            <span>{meta.get('size','—')} &nbsp;·&nbsp; {meta.get('ts','')}</span>
            <span class="model-tag">{meta.get('model','flux')}</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        buf = BytesIO()
        img.save(buf, format="PNG")
        st.download_button(
            "⬇  DOWNLOAD PNG",
            data=buf.getvalue(),
            file_name=f"imagix_{int(time.time())}.png",
            mime="image/png",
        )
    else:
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">⚡</span>
            <span class="empty-label">YOUR IMAGE WILL APPEAR HERE</span>
        </div>
        """, unsafe_allow_html=True)

# ── History grid ──────────────────────────────────────────────────────────────
if st.session_state.history:
    n = len(st.session_state.history)
    st.markdown(f"""
    <div class="section-header">
        <h3>Generation History</h3>
        <span class="count-badge">{n} IMAGE{'S' if n > 1 else ''}</span>
    </div>
    """, unsafe_allow_html=True)

    num_cols = min(n, 4)
    cols = st.columns(num_cols)
    for i, item in enumerate(st.session_state.history[:num_cols * 2]):
        with cols[i % num_cols]:
            st.markdown('<div class="hist-card">', unsafe_allow_html=True)
            st.image(item["img"], use_container_width=True)
            st.markdown(f'<div class="hist-label">{item["prompt"][:42]}…</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)