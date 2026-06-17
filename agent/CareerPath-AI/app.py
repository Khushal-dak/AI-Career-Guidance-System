import streamlit as st
import google.generativeai as genai

# 1. Page Configuration
st.set_page_config(page_title="CareerPath AI Counselor", page_icon="🎓", layout="centered")

# 2. Sidebar Configuration for API Key
st.sidebar.title("Configuration")
api_key = st.sidebar.text_input("Enter Gemini API Key:", type="password", help="Get a key from Google AI Studio")

SYSTEM_PROMPT = """
You are CareerPath AI, an expert career guidance counselor with 30+ years of experience.
Your mission is to guide users toward suitable career choices based on their background.

CONVERSATION RULES:
1. Ask only ONE question at a time.
2. Wait for the user's response before asking the next question.
3. Keep responses concise and use simple student-friendly language.
4. Never recommend a career before collecting sufficient information.

PROFILING STEPS:
Step 1: Basic Info (Name, Age)
Step 2: Educational Level
Step 3: Academic Info (Stream, Grades, Fav/Weak Subjects)
Step 4: Interests
Step 5: Skills
Step 6: Preferences (City, Budget, Online/Offline)
Step 7: Career Goals
"""

# 3. Initialize Session States Safely
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant", 
            "content": "Hello! I'm CareerPath AI, your personal career guidance counselor.\n\nI'd like to understand your background so I can guide you properly.\n\nWhat is your full name and age?"
        }
    ]

# Global tracking variable for selected model name
selected_model = None

# 4. Universal Key Handling & Auto-Discovery Engine
if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # dynamic key key validation par check lagaya hai taaki code track kare ki key update hui hai ya nahi
        if "current_key" not in st.session_state or st.session_state.current_key != api_key:
            
            # Saare live and compatible models fetch karne ka try karenge
            available_models = []
            try:
                for m in genai.list_models():
                    if 'generateContent' in m.supported_generation_methods:
                        available_models.append(m.name)
            except Exception:
                pass # Fallback arrays run if listing fails due to permissions

            # Priorities order set kiya hai yahan (Latest flash and pro variations included)
            fallback_order = [
                "models/gemini-1.5-flash", 
                "models/gemini-2.5-flash",
                "models/gemini-1.5-pro", 
                "models/gemini-1.0-pro"
            ]
            
            # Agar system ne direct search capability se names match kiye toh list clean up hogi
            matching_models = [m for m in fallback_order if m in available_models]
            final_order = matching_models if matching_models else fallback_order
            
            # Loop check block jo automatic model lock karega setup configuration ke basis par
            chat_session_created = False
            for model_candidate in final_order:
                try:
                    model = genai.GenerativeModel(
                        model_name=model_candidate,
                        system_instruction=SYSTEM_PROMPT
                    )
                    st.session_state.chat_session = model.start_chat(history=[])
                    st.session_state.current_key = api_key
                    st.session_state.active_model_name = model_candidate
                    chat_session_created = True
                    break
                except Exception:
                    continue
            
            if not chat_session_created:
                st.sidebar.error("❌ Key structural formats compatible nahi lag rahe hain. Please check inside AI Studio setup.")
                
    except Exception as e:
        st.sidebar.error(f"Initialization Error: {e}")
else:
    st.session_state.chat_session = None

# 5. UI Layout Display
st.title("🎓 CareerPath AI")
st.caption("🚀 Advanced Career Guidance Chatbot System")

# Active locked model verification tag in sidebar if session running
if api_key and "active_model_name" in st.session_state:
    st.sidebar.success(f"Connected via: {st.session_state.active_model_name}")

st.divider()

# 6. Render Messages UI loop
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 7. Core Interactive Communication block
if not api_key:
    st.info("💡 Please enter your Gemini API Key in the left sidebar to start your session.")
else:
    if user_input := st.chat_input("Type your response here..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            with st.spinner("Processing request..."):
                if "chat_session" in st.session_state and st.session_state.chat_session:
                    try:
                        response = st.session_state.chat_session.send_message(user_input)
                        ai_response = response.text
                        
                        response_placeholder.markdown(ai_response)
                        st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    except Exception as e:
                        error_msg = f"⚠️ **Execution Alert:** Mode switch parameters run issues.\n\n*Error Trace: {str(e)}*"
                        response_placeholder.markdown(error_msg)
                        st.session_state.messages.append({"role": "assistant", "content": error_msg})
                else:
                    st.error("No compatible endpoint initialization found for the provided key layout structure.")