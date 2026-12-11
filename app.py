from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="GeoSteer | Well Placement Studio",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Embed only trusted, version-controlled project files.
root = Path(__file__).resolve().parent
page = (root / "index.html").read_text(encoding="utf-8")
engine = (root / "engine.js").read_text(encoding="utf-8")
marker = '<script src="engine.js"></script>'
if page.count(marker) != 1:
    st.error("GeoSteer engine reference is missing or ambiguous.")
    st.stop()
page = page.replace(marker, "<script>" + engine + "</script>", 1)

st.html("""
<style>
.stApp { background: #f1f1eb; }
[data-testid="stHeader"] { background: transparent; height: 0; }
[data-testid="stMainBlockContainer"] {
    max-width: none !important;
    padding: 0 !important;
}
[data-testid="stVerticalBlock"] { gap: 0 !important; }
[data-testid="stToolbar"] { display: none; }
iframe { border: 0 !important; display: block; }
</style>
""")

st.iframe(page, width="stretch", height="content", alt="GeoSteer interactive well placement simulator")
