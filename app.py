import streamlit as st
from utils import read_pdf, summarize_text

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="E-Book Summarizer",
    page_icon="📘",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f9fafb;
}

.block-container {
    padding-top: 2rem;
}

.card {
    background-color: white;
    padding: 1.5rem;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    margin-bottom: 1.5rem;
}

.footer {
    text-align: center;
    color: #888;
    font-size: 13px;
    margin-top: 3rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("📘 E-Book Summarizer")
    st.write(
        "Aplikasi berbasis **Transformer** "
        "untuk meringkas e-book secara otomatis."
    )
    st.markdown("---")
    st.caption("Model: T5-small")
    st.caption("Framework: Streamlit")

# ---------------- MAIN CONTENT ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.title("📄 Ringkas E-Book Anda")
st.write(
    "Upload e-book dalam format **PDF**, lalu klik tombol "
    "**Ringkas E-Book** untuk mendapatkan ringkasan otomatis."
)

uploaded_file = st.file_uploader(
    "📂 Upload E-Book (PDF)",
    type=["pdf"]
)

if uploaded_file:
    with st.spinner("📖 Membaca dokumen..."):
        text = read_pdf(uploaded_file)

    st.caption(f"Jumlah karakter teks: {len(text)}")

    if st.button("✨ Ringkas E-Book"):
        with st.spinner("🧠 Model sedang meringkas..."):
            summary = summarize_text(text)

        st.subheader("📝 Hasil Ringkasan")
        st.success("Ringkasan berhasil dibuat!")
        st.write(summary)

        st.download_button(
            label="⬇️ Download Ringkasan",
            data=summary,
            file_name="ringkasan.txt",
            mime="text/plain"
        )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    "<div class='footer'>"
    "© 2026 • E-Book Summarization using Transformer"
    "</div>",
    unsafe_allow_html=True
)
