import streamlit as st
import google.generativeai as genai
import zink as zn
import os
from dotenv import load_dotenv

# --- 1. Load Environment Variables ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ GEMINI_API_KEY not found in .env file.")
    st.stop()

# --- Page Config ---
st.set_page_config(page_title="Zink Shielded Chatbot", layout="centered")

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "temp_anonymized_capture" not in st.session_state:
    st.session_state.temp_anonymized_capture = None
if "active_labels" not in st.session_state:
    st.session_state.active_labels = ["person", "location", "date"] # Added 'date' by default

# --- Initialize Gemini Chat Session (With History) ---
if "chat_session" not in st.session_state:
    genai.configure(api_key=api_key)
    
    # SYSTEM INSTRUCTION: This prevents the "I can't tell you that" error.
    # We tell Gemini that these redacted tokens are valid names.
    sys_prompt = """
    You are a helpful AI assistant running inside a privacy shield. 
    You will see entities replaced with placeholders like 'person_123_REDACTED' or 'date_555_REDACTED'.
    Treat these placeholders as real, consistent entities. 
    Return them strictly as-is in your responses keeping the style as they appear in the original request.
    """
    
    model = genai.GenerativeModel("gemini-2.5-flash", system_instruction=sys_prompt)
    st.session_state.chat_session = model.start_chat(history=[])

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Callback to add labels
    def add_label():
        new_tag = st.session_state.new_tag_input.strip()
        if new_tag and new_tag not in st.session_state.active_labels:
            st.session_state.active_labels.append(new_tag)
        st.session_state.new_tag_input = ""

    st.text_input("Add a label:", key="new_tag_input", on_change=add_label)
    
    # Multiselect to manage active labels
    current_selection = st.multiselect(
        "Active Labels:",
        options=st.session_state.active_labels,
        default=st.session_state.active_labels
    )
    st.session_state.active_labels = current_selection
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.session_state.chat_session.history = []
        st.rerun()

# --- The Shielded Function ---
# Now uses the persistent 'chat_session' instead of a one-off call
@zn.shield(target_arg='prompt', labels=tuple(st.session_state.active_labels))
def get_gemini_response(prompt):
    st.session_state.temp_anonymized_capture = prompt
    try:
        # Send message to the EXISTING chat session (which has memory)
        response = st.session_state.chat_session.send_message(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# --- Main Chat Interface ---
st.title("🛡️ Zink + Gemini Chat")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "user" and "shielded_content" in msg:
            with st.expander("🔒 View what was sent"):
                st.code(msg["shielded_content"], language="text")

if prompt := st.chat_input("Type a message..."):
    # 1. User Message
    with st.chat_message("user"):
        st.markdown(prompt)
    user_msg_index = len(st.session_state.messages)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Assistant Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            final_response = get_gemini_response(prompt=prompt)
            st.markdown(final_response)
    
    # 3. Update hidden context
    if st.session_state.temp_anonymized_capture:
        st.session_state.messages[user_msg_index]["shielded_content"] = st.session_state.temp_anonymized_capture
        st.session_state.temp_anonymized_capture = None

    st.session_state.messages.append({"role": "assistant", "content": final_response})
    st.rerun()