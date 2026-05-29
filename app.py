import streamlit as st
import google.generativeai as genai
from gtts import gTTS
import os
import base64

# ডার্ক মোড এবং ইউজার ইন্টারফেস ডিজাইন (No Images, Only Dark UI)
st.set_page_config(page_title="BD AI Voice Assistant", page_layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #050508; color: #e2e8f0; }
    h1 { color: #00ff66; font-family: 'Courier New', monospace; text-align: center; border-bottom: 2px solid #2a3447; padding-bottom: 15px; }
    .stButton>button { background-color: #121620; color: #00e5ff; border: 1px solid #00e5ff; border-radius: 8px; width: 100%; padding: 10px; }
    .stButton>button:hover { background-color: #00e5ff; color: #050508; }
    </style>
""", unsafe_import_allowed=True)

st.markdown("<h1>🇧🇩 BD AI VOICE ASSISTANT</h1>", unsafe_import_allowed=True)

# এখানে আপনার আসল API Key বসাবেন (নিচে স্টেপ ২-এ চাবি পাওয়ার নিয়ম বলা আছে)
GOOGLE_API_KEY = "আপনার_গুগল_API_KEY_এখানে_বসান" 
genai.configure(api_key=GOOGLE_API_KEY)

# এআই-এর ট্রেইনিং ইনস্ট্রাকশন (নাম পরিবর্তন করে 'আকাশ' করা হয়েছে)
system_instruction = """
তোমার নাম 'আকাশ'। তোমাকে যদি কেউ জিজ্ঞেস করে "তোমাকে কে বানিয়েছে?" বা এই সম্পর্কিত কিছু, তুমি উত্তর দেবে: "আমাকে তৈরি করেছে আকাশ।"
তুমি বাংলাদেশের একজন ডেডিকেটেড এআই অ্যাসিস্ট্যান্ট। ইউজার তোমাকে বাংলাদেশ সম্পর্কিত যেকোনো প্রশ্ন করবে।
তোমার বৈশিষ্ট্যসমূহ:
১. তোমাকে অবশ্যই খাঁটি বাংলা ভাষায় উত্তর দিতে হবে।
২. উত্তরগুলো সংক্ষিপ্ত, নির্ভুল এবং স্পষ্ট হতে হবে যাতে ভয়েসে শুনতে ভালো লাগে।
৩. বাংলাদেশ ছাড়া অন্য কোনো দেশের প্রশ্ন করলে বিনীতভাবে বলবে যে তুমি কেবল বাংলাদেশ সম্পর্কিত প্রশ্নের উত্তর দাও।
"""

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=system_instruction
)

# ভয়েস সিলেকশন
st.sidebar.title("🎛️ কন্ট্রোল প্যানেল")
voice_gender = st.sidebar.radio("ভয়েস লিঙ্গ নির্বাচন করুন:", ("মহিলা কন্ঠ (Female)", "পুরুষ কন্ঠ (Male)"))

# ভয়েস জেনারেটর ফাংশন
def generate_voice(text, gender):
    if gender == "মহিলা কন্ঠ (Female)":
        tts = gTTS(text=text, lang='bn', slow=False)
    else:
        tts = gTTS(text=text, lang='bn', tld='co.in', slow=False) # পুরুষালী টোন হ্যাক
        
    tts.save("response.mp3")
    
    with open("response.mp3", "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""<audio autoplay="true"><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>"""
        st.markdown(md, unsafe_import_allowed=True)

# ইউজার ইনপুট বক্স
user_query = st.text_input("বাংলাদেশ সম্পর্কে আপনার প্রশ্নটি এখানে টাইপ করুন:", placeholder="যেমন: বাংলাদেশের রাজধানী কী?")

if st.button("এআই-কে জিজ্ঞাসা করুন (ASK AI)"):
    if user_query.strip() == "":
        st.warning("অনুগ্রহ করে কিছু টাইপ করুন!")
    else:
        with st.spinner("টার্মিনাল প্রসেসিং..."):
            try:
                response = model.generate_content(user_query)
                ai_response_text = response.text
                
                st.markdown(f"### 🤖 এআই উত্তর:")
                st.info(ai_response_text)
                
                generate_voice(ai_response_text, voice_gender)
                st.success("🔊 ভয়েস প্লে হচ্ছে...")
                
            except Exception as e:
                st.error("কোথাও একটি ভুল হয়েছে! আপনার API Key ঠিক আছে কি না বা কোডে বসিয়েছেন কি না চেক করুন।")