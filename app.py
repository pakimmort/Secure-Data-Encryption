import streamlit as st
import base64
import os
import hashlib

st.set_page_config(page_title="🔒 Secure Data Encryption (Lightweight)", page_icon="🔒")
st.title("🔒 Secure Data Encryption (Lightweight)")

# Key handling
if "key" not in st.session_state:
    st.session_state["key"] = base64.urlsafe_b64encode(os.urandom(16)).decode()

st.subheader("Encryption Key")
key_input = st.text_input("Key", value=st.session_state["key"])
if key_input:
    st.session_state["key"] = key_input

# Simple XOR cipher
def xor_encrypt(data: bytes, key: str) -> bytes:
    key_hash = hashlib.sha256(key.encode()).digest()
    return bytes([b ^ key_hash[i % len(key_hash)] for i, b in enumerate(data)])

def encrypt_text(text: str, key: str) -> str:
    return base64.urlsafe_b64encode(xor_encrypt(text.encode(), key)).decode()

def decrypt_text(token: str, key: str) -> str:
    try:
        raw = base64.urlsafe_b64decode(token.encode())
        return xor_encrypt(raw, key).decode()
    except Exception:
        return "[Decryption failed]"

mode = st.radio("Mode", ["Text", "File"], horizontal=True)

if mode == "Text":
    text = st.text_area("Enter text")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Encrypt"):
            st.session_state["cipher"] = encrypt_text(text, st.session_state["key"])
            st.code(st.session_state["cipher"])
    with col2:
        if st.button("Decrypt"):
            if "cipher" in st.session_state:
                plain = decrypt_text(st.session_state["cipher"], st.session_state["key"])
                st.text_area("Decrypted", value=plain, height=150)
            else:
                st.warning("Nothing to decrypt yet.")

else:  # File mode
    up = st.file_uploader("Upload file")
    if up:
        data = up.read()
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Encrypt File"):
                token = xor_encrypt(data, st.session_state["key"])
                st.download_button("Download Encrypted", data=base64.urlsafe_b64encode(token), file_name=up.name + ".enc")
        with col2:
            if st.button("Decrypt File"):
                try:
                    raw = base64.urlsafe_b64decode(data)
                    plain = xor_encrypt(raw, st.session_state["key"])
                    st.download_button("Download Decrypted", data=plain, file_name="decrypted_" + up.name)
                except Exception as e:
                    st.error(f"Decryption failed: {e}")

st.caption("⚠ This is a simple XOR-based demo. Use real encryption (e.g., Fernet) for sensitive data.")
