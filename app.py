import streamlit as st
import subprocess
import os
import socket

st.set_page_config(
    page_title="CSE Bot — GCET Jammu",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Start HTTP server for chatbot.html ────────────────────────
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8502

def is_port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) != 0

if "server_started" not in st.session_state:
    if is_port_free(PORT):
        subprocess.Popen(
            ["python", "-m", "http.server", str(PORT), "--directory", THIS_DIR, "--bind", "0.0.0.0"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    st.session_state.server_started = True

# Use the same hostname the browser is using so the iframe resolves correctly
# whether running on localhost or a LAN IP like 192.168.x.x
CHAT_URL = f"http://localhost:{PORT}/chatbot.html"

# ── Hide Streamlit chrome ─────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
  #MainMenu, footer, header { visibility: hidden; }
  html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif !important; }
  .block-container { padding: 0 !important; max-width: 100% !important; }
  .appview-container { margin-top: 0 !important; }
  [data-testid="stVerticalBlock"] { gap: 0 !important; }
  .stApp { background: #0b1d3a !important; }
  section[data-testid="stSidebar"] {
    background: #0d1f3c !important;
    border-right: 1px solid rgba(255,255,255,0.08);
  }
  section[data-testid="stSidebar"] > div { padding-top: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <style>
      .sb-brand { display:flex;align-items:center;gap:12px;padding:18px 4px 16px 4px;border-bottom:1px solid rgba(255,255,255,0.08);margin-bottom:18px; }
      .sb-icon  { width:38px;height:38px;flex-shrink:0;background:linear-gradient(135deg,#1a6cf7,#7c5cfc);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700;color:#fff;box-shadow:0 4px 14px rgba(26,108,247,0.4); }
      .sb-title { font-size:15px;font-weight:700;color:#e8edf5; }
      .sb-sub   { font-size:10px;color:#8a9ab8;letter-spacing:.4px;margin-top:1px; }
      .sb-sec   { font-size:9.5px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#8a9ab8;margin:16px 0 9px 0; }
      .sb-about { background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);border-radius:12px;padding:14px 15px;margin-bottom:4px; }
      .sb-about h4 { font-size:13px;font-weight:600;color:#e8edf5;margin-bottom:5px; }
      .sb-about p  { font-size:11.5px;color:#8a9ab8;line-height:1.65; }
      .feat { display:flex;align-items:flex-start;gap:10px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);border-radius:10px;padding:10px 12px;margin-bottom:7px; }
      .fi   { font-size:16px;flex-shrink:0;margin-top:1px; }
      .feat strong { font-size:12px;font-weight:600;color:#e8edf5;display:block; }
      .feat span   { font-size:11px;color:#8a9ab8; }
      .stats { display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-bottom:4px; }
      .stat  { background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);border-radius:10px;padding:11px;text-align:center; }
      .stat-n { font-size:19px;font-weight:700;background:linear-gradient(135deg,#1a6cf7,#00d4aa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text; }
      .stat-l { font-size:10px;color:#8a9ab8;margin-top:2px; }
      .chips  { display:flex;flex-wrap:wrap;gap:6px; }
      .chip   { font-size:10px;padding:4px 10px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);border-radius:20px;color:#8a9ab8; }
      .credit { display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);border-radius:12px;padding:12px 13px;margin-top:16px; }
      .av     { width:33px;height:33px;border-radius:50%;background:linear-gradient(135deg,#1a6cf7,#7c5cfc);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:#fff;flex-shrink:0; }
      .cr-name { font-size:12px;font-weight:600;color:#e8edf5; }
      .cr-role { font-size:10.5px;color:#8a9ab8; }
    </style>
    <div class="sb-brand">
      <div class="sb-icon">CS</div>
      <div><div class="sb-title">CSE Bot</div><div class="sb-sub">GCET Jammu · Computer Science &amp; Engg.</div></div>
    </div>
    <div class="sb-sec">About</div>
    <div class="sb-about">
      <h4>Department AI Assistant</h4>
      <p>Intelligent chatbot for CSE dept. at GCET Jammu — answers queries on faculty, syllabus, labs, attendance &amp; more.</p>
    </div>
    <div class="sb-sec">Capabilities</div>
    <div class="feat"><div class="fi">👨‍🏫</div><div><strong>Faculty Info</strong><span>Names, designations, email IDs &amp; bios</span></div></div>
    <div class="feat"><div class="fi">📚</div><div><strong>Syllabus &amp; Subjects</strong><span>Semester-wise subjects with PDF links</span></div></div>
    <div class="feat"><div class="fi">🔬</div><div><strong>Labs &amp; Facilities</strong><span>All 6 labs with details &amp; info</span></div></div>
    <div class="feat"><div class="fi">🎯</div><div><strong>Activities &amp; Clubs</strong><span>Events, coding clubs &amp; activities</span></div></div>
    <div class="sb-sec">Statistics</div>
    <div class="stats">
      <div class="stat"><div class="stat-n">6</div><div class="stat-l">Laboratories</div></div>
      <div class="stat"><div class="stat-n">8</div><div class="stat-l">Semesters</div></div>
      <div class="stat"><div class="stat-n">24/7</div><div class="stat-l">Available</div></div>
      <div class="stat"><div class="stat-n">AI</div><div class="stat-l">Powered</div></div>
    </div>
    <div class="sb-sec">Built With</div>
    <div class="chips">
      <span class="chip">Zapier Chatbot</span><span class="chip">Knowledge Base</span>
      <span class="chip">LLM</span><span class="chip">Streamlit</span><span class="chip">HTML/CSS</span>
    </div>
    <div class="credit">
      <div class="av">G</div>
      <div>
        <div class="cr-name">CSE Bot · Final Year Project</div>
        <div class="cr-role">GCET Jammu · Dept. of Computer Science</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── MAIN: topbar + chatbot iframe ─────────────────────────────
st.markdown(f"""
<style>
  .rainbow {{
    height:3px;
    background:linear-gradient(90deg,#1a6cf7,#00d4aa,#7c5cfc,#1a6cf7);
    background-size:200% 100%;
    animation:shimmer 3s linear infinite;
  }}
  @keyframes shimmer{{0%{{background-position:0%}}100%{{background-position:200%}}}}

  .topbar {{
    display:flex; align-items:center; justify-content:space-between;
    padding:13px 28px;
    border-bottom:1px solid rgba(255,255,255,0.09);
    background:rgba(11,29,58,0.95);
  }}
  .tl {{ display:flex; align-items:center; gap:10px; }}
  .dot {{
    width:9px; height:9px; border-radius:50%;
    background:#00d4aa; box-shadow:0 0 8px rgba(0,212,170,.8);
    animation:pulse 2s infinite; flex-shrink:0;
  }}
  @keyframes pulse{{0%,100%{{opacity:1;transform:scale(1)}}50%{{opacity:.6;transform:scale(1.35)}}}}
  .t-title {{ font-size:14px; font-weight:600; color:#e8edf5; }}
  .t-sub   {{ font-size:11px; color:#8a9ab8; margin-top:1px; }}
  .tr      {{ display:flex; gap:8px; align-items:center; }}
  .tag     {{ font-family:'JetBrains Mono',monospace; font-size:10px; font-weight:500; padding:4px 10px; border-radius:20px; border:1px solid; }}
  .tg      {{ color:#00d4aa; border-color:rgba(0,212,170,.3); background:rgba(0,212,170,.08); }}
  .tb      {{ color:#60a5fa; border-color:rgba(96,165,250,.3); background:rgba(96,165,250,.08); }}

  /* The iframe fills everything below the topbar */
  .chat-frame {{
    width: 100%;
    height: calc(100vh - 58px);
    border: none;
    display: block;
  }}
</style>

<div class="rainbow"></div>
<div class="topbar">
  <div class="tl">
    <div class="dot"></div>
    <div>
      <div class="t-title">CSE Bot is online</div>
      <div class="t-sub">Ask anything about the Computer Science &amp; Engineering department</div>
    </div>
  </div>
  <div class="tr">
    <span class="tag tg">● Live</span>
    <span class="tag tb">AI Powered</span>
  </div>
</div>

<iframe
  class="chat-frame"
  src="{CHAT_URL}"
  title="CSE Bot"
  allow="clipboard-read; clipboard-write; microphone">
</iframe>
""", unsafe_allow_html=True)