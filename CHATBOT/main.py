import streamlit as st
from openai import OpenAI

model_ia = OpenAI(api_key="")

st.write("# Ventureli's ChatbotI.A.") #markdown

if not "list_message" in st.session_state:
    st.session_state["list_message"] = []

txt_user = st.chat_input("Ask something") 

for message in st.session_state["list_message"]:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).write(content)

if txt_user:
    print(txt_user)
    st.chat_message("user").write(txt_user)
    message_user = {"role": "user", "content": txt_user}
    st.session_state["list_message"].append(message_user)

    response_ia = model_ia.chat.completions.create(
        messages=st.session_state["list_message"],
        model="gpt-4o" 
    )


    txt_response_ia = response_ia.choices[0].message.content
    
    st.chat_message('assistant').write(txt_response_ia)
    message_ia = {"role": "assistant", "content": txt_response_ia}
    st.session_state["list_message"].append(message_ia)
