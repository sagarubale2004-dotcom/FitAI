import streamlit as st
from PIL import Image

# ✅ MUST BE THE FIRST COMMAND
st.set_page_config(page_title="FitnessTracker - AI Fitness & Diet Tracker", page_icon="🔥", layout="wide")

# ✅ Apply Global Styling
st.markdown(
    """
    <style>
        /* Apply background color to the entire page */
        [data-testid="stAppViewContainer"], html, body {
            background: linear-gradient(120deg, #001F3F, #000000);
            color: white;
            height: 100vh;
            overflow: hidden;
        }

        /* ✅ Make Top Bar Match Background */
        [data-testid="stHeader"] {
            background: linear-gradient(120deg, #001F3F, #000000);
            color: white;
        }

        /* Hide Sidebar */
        section[data-testid="stSidebar"], [data-testid="stSidebarNav"], header { display: none; }

        /* Text Styling */
        .big-font { font-size: 50px !important; font-weight: bold;  color: #99ddff; /* Sky Blue */ text-align: left; }
        .sub-font { font-size: 22px !important; color: #99ddff; text-align: left; } /* Light Blue */
        p, span, div { color: #f0f0f0 !important; } /* Light Gray */

        /* Button Styling */
        .stButton>button {
            background-color: #00ccff; /* Bright Cyan */
            color: #000000 !important; /* Black Text */
            font-size: 18px;
            font-weight: bold;
            padding: 10px 20px;
            border-radius: 8px;
            border: none;
            cursor: pointer;
        }
        .stButton>button:hover {
            background-color: #00a3cc; /* Darker Cyan */
        }

        /* Layout */
        .button-style { display: flex; justify-content: flex-start; margin-top: 30px; }
    </style>
    """,
    unsafe_allow_html=True
)

# Layout
col1, col2 = st.columns([1.2, 0.8])

with col1:
    st.markdown('<p class="big-font">🔥 FitnessTracker</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-font">AI-Powered Fitness Tracking & Personalized Diet Planning</p>', unsafe_allow_html=True)
    st.write("FitnessTracker is your smart AI companion that helps you track calories, optimize your diet, and achieve your fitness goals effortlessly. Start your transformation today!")

    # Button inside a div for styling
    st.markdown('<div class="button-style">', unsafe_allow_html=True)
    if st.button("🚀 Try FitnessTracker Now!"):
        st.switch_page("pages/Main.py")  # Redirects to main app
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    image_path = "data/fitness_banner.jpg"
    try:
        img = Image.open(image_path)
        st.image(img, use_container_width=False, width=400)
    except:
        st.warning("⚠️ Image not found!")

# Footer
st.markdown("---")
st.markdown("💡 *Track your calories, stay fit, and eat healthy with FitnessTracker!* 🏋️‍♂️")
