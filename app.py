from pathlib import Path
import streamlit as st

st.set_page_config(page_title="WeatherGPT", page_icon="☂️", layout="wide")

# Inside an iframe, "#chat" links would reload the whole app, so switch pages in place.
NAV = """<script>
document.addEventListener('click', e => {
  const a = e.target.closest('a[href^="#"]');
  if (!a) return;
  e.preventDefault();
  const id = a.getAttribute('href').slice(1);
  document.querySelectorAll('section').forEach(s => s.classList.toggle('on', s.id === id));
  document.querySelectorAll('nav a').forEach(n => n.classList.toggle('on', n.getAttribute('href') === '#' + id));
});
</script></body>"""

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
st.iframe(html.replace("</body>", NAV), height=850)
