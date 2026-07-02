import streamlit as st
from config import BRAND_TONES
from text_gen import generate_tagline, generate_blog, generate_social
from image_gen import generate_hero_image
from video_gen import generate_promo_video

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Content Engine",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.card {
    background: #ffffff;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 16px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    border: 1px solid #f0f0f0;
}
.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 10px;
}
.card-content {
    font-size: 15px;
    color: #111827;
    line-height: 1.6;
}
.tagline-text {
    font-size: 22px;
    font-weight: 700;
    color: #1d4ed8;
}
.status-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
defaults = {
    "tagline": None, "blog": None, "social": None,
    "image_bytes": None, "video_url": None,
    "status": "", "running": False, "error": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Helpers ───────────────────────────────────────────────────────────────────
def card(title: str, content: str, extra_class: str = "") -> str:
    return f"""
    <div class="card">
        <div class="card-title">{title}</div>
        <div class="card-content {extra_class}">{content}</div>
    </div>"""


def copy_button(label: str, text: str, key: str):
    st.code(text, language=None)
    st.caption(f"↑ Select all to copy · {label}")


def run_pipeline(product: str, audience: str, tone: str):
    st.session_state.running = True
    st.session_state.error = None
    # Reset outputs
    for k in ["tagline", "blog", "social", "image_bytes", "video_url"]:
        st.session_state[k] = None

    steps = [
        ("Generating Tagline...", "tagline"),
        ("Generating Blog...", "blog"),
        ("Generating Social Posts...", "social"),
        ("Generating Hero Image...", "image"),
        ("Generating Promotional Video...", "video"),
    ]

    try:
        # Step 1 – Tagline
        st.session_state.status = steps[0][0]
        st.session_state.tagline = generate_tagline(product, audience, tone)

        # Step 2 – Blog
        st.session_state.status = steps[1][0]
        st.session_state.blog = generate_blog(
            product, audience, tone, st.session_state.tagline
        )

        # Step 3 – Social
        st.session_state.status = steps[2][0]
        st.session_state.social = generate_social(
            product, audience, tone, st.session_state.tagline
        )

        # Step 4 – Image
        st.session_state.status = steps[3][0]
        st.session_state.image_bytes = generate_hero_image(
            product, st.session_state.tagline, tone
        )

        # Step 5 – Video
        st.session_state.status = steps[4][0]
        st.session_state.video_url = generate_promo_video(st.session_state.image_bytes)

        st.session_state.status = "✅ Campaign generated successfully!"

    except Exception as e:
        st.session_state.error = str(e)
        st.session_state.status = "❌ Generation stopped due to an error."
    finally:
        st.session_state.running = False


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🚀 AI Content Engine")
    st.caption("Generate a full marketing campaign from a single brief.")
    st.divider()

    product = st.text_input("Product Name", placeholder="e.g. EcoBreeze Water Bottle")
    audience = st.text_input("Target Audience", placeholder="e.g. Eco-conscious millennials")
    tone = st.selectbox("Brand Tone", BRAND_TONES)

    st.divider()

    generate_btn = st.button(
        "⚡ Generate Campaign Suite",
        use_container_width=True,
        type="primary",
        disabled=st.session_state.running,
    )

    if st.session_state.status:
        st.caption(st.session_state.status)

    if st.session_state.error:
        st.error(st.session_state.error)

# ── Trigger pipeline ──────────────────────────────────────────────────────────
if generate_btn:
    if not product.strip() or not audience.strip():
        st.sidebar.error("Please fill in Product Name and Target Audience.")
    else:
        run_pipeline(product.strip(), audience.strip(), tone)
        st.rerun()

# ── Main layout ───────────────────────────────────────────────────────────────
st.header("Campaign Dashboard")

col_text, col_visual = st.columns([1.1, 0.9], gap="large")

# ── Left column – Text Assets ─────────────────────────────────────────────────
with col_text:
    st.subheader("📝 Text Assets")

    # Tagline
    if st.session_state.running and not st.session_state.tagline:
        with st.spinner("Generating Tagline..."):
            st.empty()
    elif st.session_state.tagline:
        st.markdown(card("🏷 Campaign Tagline", st.session_state.tagline, "tagline-text"), unsafe_allow_html=True)
        copy_button("tagline", st.session_state.tagline, "copy_tagline")

    # Blog
    if st.session_state.running and st.session_state.tagline and not st.session_state.blog:
        with st.spinner("Generating Blog..."):
            st.empty()
    elif st.session_state.blog:
        st.markdown(card("📖 Blog Introduction", st.session_state.blog.replace("\n", "<br>")), unsafe_allow_html=True)
        copy_button("blog intro", st.session_state.blog, "copy_blog")

    # Social
    if st.session_state.running and st.session_state.blog and not st.session_state.social:
        with st.spinner("Generating Social Posts..."):
            st.empty()
    elif st.session_state.social:
        social = st.session_state.social
        st.markdown(card("🐦 Twitter / X", social.get("twitter", "")), unsafe_allow_html=True)
        copy_button("tweet", social.get("twitter", ""), "copy_tw")

        st.markdown(card("📸 Instagram", social.get("instagram", "").replace("\n", "<br>")), unsafe_allow_html=True)
        copy_button("instagram caption", social.get("instagram", ""), "copy_ig")

        st.markdown(card("💼 LinkedIn", social.get("linkedin", "").replace("\n", "<br>")), unsafe_allow_html=True)
        copy_button("linkedin post", social.get("linkedin", ""), "copy_li")

# ── Right column – Visual Assets ──────────────────────────────────────────────
with col_visual:
    st.subheader("🎨 Visual Assets")

    # Hero image
    if st.session_state.running and st.session_state.social and not st.session_state.image_bytes:
        with st.spinner("Generating Hero Image..."):
            st.empty()
    elif st.session_state.image_bytes:
        st.markdown('<div class="card"><div class="card-title">🖼 Hero Image</div></div>', unsafe_allow_html=True)
        st.image(st.session_state.image_bytes, use_container_width=True)

    # Video
    if st.session_state.running and st.session_state.image_bytes and not st.session_state.video_url:
        with st.spinner("Generating Promotional Video..."):
            st.empty()
    elif st.session_state.video_url:
        st.markdown('<div class="card"><div class="card-title">🎬 Promotional Video</div></div>', unsafe_allow_html=True)
        st.video(st.session_state.video_url)

# ── Empty state ───────────────────────────────────────────────────────────────
if not any([
    st.session_state.tagline, st.session_state.blog, st.session_state.social,
    st.session_state.image_bytes, st.session_state.video_url,
]) and not st.session_state.running:
    st.info("👈 Fill in the product details in the sidebar and click **Generate Campaign Suite** to get started.")
