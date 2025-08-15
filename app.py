import streamlit as st
from cryptography.fernet import Fernet

st.title("🔒 Secure Data Encryption")
if "key" not in st.session_state:
    st.session_state["key"]=Fernet.generate_key()
key=st.session_state["key"]
f=Fernet(key)
st.write("Key:", key.decode())

text=st.text_area("Text")
col1,col2=st.columns(2)
if col1.button("Encrypt"):
    st.session_state["token"]=f.encrypt(text.encode())
    st.code(st.session_state["token"])
if col2.button("Decrypt"):
    try:
        st.write(f.decrypt(st.session_state["token"]).decode())
    except Exception as e:
        st.error(e)
