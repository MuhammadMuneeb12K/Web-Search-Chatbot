import streamlit as st
st.set_page_config(page_title="My Chatbot", layout="wide")
st.title("Chatbot Agent")
st.write("Interact with Chatbot Agent")
system_prompt=st.text_area("Define your AI Agent: ", height=70, placeholder="Type your system prompt here...")
allow_web_search=st.checkbox("Allow Web Search")
user_query=st.text_area("Ask your question here: ", height=150, placeholder="Type anything...")

API_URL="http://127.0.0.1:9999/chat"

if st.button("Ask Agent!"):
    if user_query.strip():
        import requests
        payload={
            "model_name": "llama-3.1-8b-instant",
            "model_provider": "Groq",
            "system_prompt": system_prompt,
            "messages": [user_query],
            "websearch": allow_web_search
        }
        response=requests.post(API_URL, json=payload)
        if response.status_code==200:
            response_data = response.json()
            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.subheader("Agent Response")
                st.markdown(f"**Final Response** {response_data}")