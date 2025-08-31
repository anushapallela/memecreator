import streamlit as st
import os
from io import BytesIO
import csv
from datetime import datetime

# --- Import our custom modules ---
from meme_generator import generate_meme
from ai_helper import get_ai_suggestion


# --- Page Configuration ---
st.set_page_config(
    page_title="The Meme Studio",
    page_icon="🎨",
    layout="wide"
)

# --- Custom CSS ---
css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap');
    body { background-color: #F0F2F5; color: #1c1e21; font-family: 'Inter', sans-serif; }
    h1 { font-weight: 700; color: #1c1e21; }
    h3 { font-weight: 500; color: #333; }
    .meme-card { background-color: #FFFFFF; border-radius: 12px; padding: 1rem; margin-bottom: 1rem; text-align: center; border: 1px solid #dce1e6; transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05); }
    .meme-card:hover { transform: translateY(-4px); box-shadow: 0 8px 16px rgba(0, 0, 0, 0.08); }
    .meme-card img { border-radius: 6px; }
    .stButton>button { border-radius: 8px; font-weight: 500; padding: 0.5rem 1rem; transition: background-color 0.2s ease; }
    .stButton>button[kind="primary"] { background-color: #0062E6; color: white; border: none; }
    .stButton>button[kind="primary"]:hover { background-color: #0052cc; }
    .stButton>button[kind="secondary"] { background-color: #e4e6eb; color: #1c1e21; border: 1px solid #dce1e6; }
    .stButton>button[kind="secondary"]:hover { background-color: #dce1e6; }
    .stTextArea textarea { background-color: #FFFFFF; border-radius: 8px; border: 1px solid #dce1e6; color: #1c1e21; font-size: 1.1em; }
    .stTextArea textarea:focus { border-color: #0062E6; box-shadow: 0 0 0 2px rgba(0, 98, 230, 0.2); }
</style>
"""
st.markdown(css, unsafe_allow_html=True)


# --- App State Initialization ---
# --- Main App Logic: Three-State UI (Select -> Caption -> Share) ---
if 'selected_template' not in st.session_state:
    st.session_state.selected_template = None
if 'generated_meme' not in st.session_state:
    st.session_state.generated_meme = None

# --- Load Templates ---
try:
    template_dir = os.path.join(os.path.dirname(__file__), "templates")
    template_files = os.listdir(template_dir)
except FileNotFoundError:
    st.error("The 'templates' folder was not found. Please create it and add some meme images.")
    st.stop()


# --- Main App Title ---
st.title("🎨 The Meme Studio")

# --- CORE LOGIC ---
if st.session_state.selected_template is None:
    # --- STATE 1: SELECTION ---
    st.header("Step 1: Select a Template", divider=True)
    cols = st.columns(4)
    for i, template_file in enumerate(template_files):
        with cols[i % 4]:
            st.markdown(f'<div class="meme-card">', unsafe_allow_html=True)
            template_path = os.path.join(template_dir, template_file)
            st.image(template_path, use_container_width=True)
            if st.button(f"Use", key=f"btn_{template_file}", use_container_width=True, type="secondary"):
                st.session_state.selected_template = template_file
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.generated_meme is None:
    # --- STATE 2: CAPTIONING & GENERATION ---
    st.header("Step 2: Add Your Caption", divider=True)
    selected_image_path = os.path.join(template_dir, st.session_state.selected_template)
    
    col1, col2 = st.columns([0.4, 0.6])
    with col1:
        st.subheader("Your Template")
        st.image(selected_image_path, use_container_width=True)
        if st.button("⬅️ Back to Templates", use_container_width=True, type="secondary"):
            st.session_state.selected_template = None
            st.rerun()

    with col2:
        st.subheader("Enter Text")
        user_text = st.text_area("Caption:", height=100, placeholder="Keep it simple and witty...")

        # --- NEW: AI ASSISTANT UI ---
        with st.expander("💡 Need an idea? Ask our AI Assistant!"):
            ai_topic = st.text_input("What is the meme about?", placeholder="e.g., Monday mornings, exams, chai...")
            if st.button("Get AI Suggestion"):
                if ai_topic:
                    with st.spinner("AI is thinking..."):
                        suggestion = get_ai_suggestion(ai_topic)
                        st.info(f"AI Suggestion: **{suggestion}**")
                else:
                    st.warning("Please enter a topic for the AI.")
        
        # --- GENERATE BUTTON ---
        if st.button("Generate Meme", use_container_width=True, type="primary"):
            if user_text:
                with st.spinner("Processing..."):
                    final_meme = generate_meme(template_path=selected_image_path, text=user_text)
                    if final_meme:
                        st.session_state.generated_meme = final_meme
                        
                        # --- NEW: CORPUS COLLECTION LOGIC ---
                        try:
                            corpus_path = 'corpus.csv'
                            file_exists = os.path.isfile(corpus_path)
                            with open(corpus_path, "a", newline="", encoding="utf-8") as f:
                                writer = csv.writer(f)
                                # Write header only if file is new
                                if not file_exists:
                                    writer.writerow(["timestamp", "template", "text"])
                                writer.writerow([datetime.now().isoformat(), st.session_state.selected_template, user_text])
                        except Exception as e:
                            print(f"Error writing to corpus: {e}") # Log error but don't crash the app
                        
                        st.rerun()
            else:
                st.warning("Please enter a caption.")

else:
    # --- STATE 3: SHARING ---
    st.header("Step 3: Save Your Creation", divider=True)
    st.image(st.session_state.generated_meme, use_container_width=True)
    buf = BytesIO()
    st.session_state.generated_meme.save(buf, format="PNG")
    byte_im = buf.getvalue()
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(label="⬇️ Download Image", data=byte_im, file_name="my_meme.png", mime="image/png", use_container_width=True, type="primary")
    with col2:
        if st.button("🎨 Create Another", use_container_width=True, type="secondary"):
            st.session_state.selected_template = None
            st.session_state.generated_meme = None
            st.rerun()