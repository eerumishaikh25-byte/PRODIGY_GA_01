import html
import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

st.set_page_config(
    page_title="MysteryGPT | AI Story Studio",
    page_icon="🔍",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #081426, #102443, #0B1930);
    color: #EAF2FF;
}
.block-container {max-width: 1050px; padding-top: 2rem;}
h1,h2,h3 {color:#F3F7FF !important;}
p,label,.stMarkdown {color:#DCE8F8;}
.hero {
    background:linear-gradient(120deg,#17365F,#102747);
    padding:30px;border-radius:18px;border:1px solid #315580;
    margin-bottom:24px;
}
.hero h1 {color:white !important;font-size:42px;}
.hero p {color:#D2E2F5 !important;}
.stTextArea textarea {
    background:#0C1D35 !important;color:#F2F7FF !important;
    border:1px solid #45658B !important;border-radius:10px !important;
}
.stTextArea textarea::placeholder {color:#AFC3DD !important;}
.stTextArea label,.stSlider label {color:#E4EEFC !important;}
.stButton>button {
    background:linear-gradient(90deg,#2466AD,#3889D8);
    color:white !important;border:0;border-radius:10px;
    width:100%;font-weight:700;padding:12px;
}
.stDownloadButton>button {
    background:#173D68;color:white !important;
    border:1px solid #4B83BC;border-radius:9px;width:100%;
}
.story-output {
    background:#10233E;border-left:4px solid #58A6F6;
    border-radius:10px;padding:22px;color:#E5EFFC;
    line-height:1.8;font-size:16px;white-space:pre-wrap;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🔍 MysteryGPT</h1>
<p><b>AI-Powered Mystery & Detective Story Generator</b></p>
<p>Enter a creative prompt and turn your imagination into a suspenseful story.</p>
</div>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained("mystery_gpt2")
    model = AutoModelForCausalLM.from_pretrained("mystery_gpt2")
    model.eval()
    return tokenizer, model

try:
    tokenizer, model = load_model()
    st.success("MysteryGPT model loaded successfully!")
except Exception as e:
    st.error(f"Could not load model: {e}")
    st.stop()

st.subheader("✍️ Create Your Mystery Story")
prompt = st.text_area(
    "Enter your story prompt",
    placeholder="Example: Detective Mira arrived at the abandoned railway station just before midnight...",
    height=140
)
max_tokens = st.slider("Story length (new tokens)", 60, 220, 140, 10)

if st.button("✨ Generate Mystery Story"):
    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Writing your mystery story..."):
            inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=256)
            with torch.no_grad():
                output = model.generate(
                    **inputs,
                    max_new_tokens=max_tokens,
                    do_sample=True,
                    temperature=0.75,
                    top_k=40,
                    top_p=0.90,
                    repetition_penalty=1.20,
                    no_repeat_ngram_size=3,
                    pad_token_id=tokenizer.eos_token_id,
                    eos_token_id=tokenizer.eos_token_id,
                )
            story = tokenizer.decode(output[0], skip_special_tokens=True)

        st.subheader("📖 Your Generated Mystery")
        safe_story = html.escape(story)
        st.markdown(
            f'<div class="story-output">{safe_story}</div>',
            unsafe_allow_html=True
        )
        st.download_button(
            "⬇️ Download Story",
            data=story,
            file_name="MysteryGPT_Story.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("MysteryGPT | Python • Streamlit • PyTorch • GPT-2 | Prodigy Infotech Generative AI Internship")
