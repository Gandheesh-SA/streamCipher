import streamlit as st
import base64
from backend.crypto.keystream import repeating_key_keystream, generated_keystream
from backend.crypto.xor_cipher import xor

if "ciphertext" not in st.session_state:
    st.session_state.ciphertext = ""

if "mode" not in st.session_state:
    st.session_state.mode = ""

st.title("Welcome to the World of StreamCipher")
st.write("Welcome to Mr. Encryptor & Mr. Decryptor")

col1, col2 = st.columns(2)

with col1:
    st.header("Mr. Encryptor")
    st.write("Encrypt your messages with ease!")
    plaintext = st.text_area("Enter plaintext to encrypt:")
    key = st.text_input("Enter encryption key:")
    mode = st.selectbox(
        "Select encryption mode:",
        ["Repeating Key (Insecure)", "Keystream (Secure)"]
    )
    send = st.button("Send")

with col2:
    st.header("Mr. Decryptor")
    st.write("Received Encrypted Message!")
    st.code(st.session_state.ciphertext)
    decrypt_key = st.text_input("Enter key to decrypt")
    decrypt = st.button("Decrypt")

if send and plaintext and key:
    st.session_state.mode = mode

    if mode == "Repeating Key (Insecure)":
        keystream = repeating_key_keystream(key, len(plaintext))
    else:
        keystream = generated_keystream(key, len(plaintext))

    raw_ciphertext = xor(plaintext, keystream)

    encoded_ciphertext = base64.b64encode(
        raw_ciphertext.encode("latin1")
    ).decode()

    st.session_state.ciphertext = encoded_ciphertext

if decrypt and decrypt_key and st.session_state.ciphertext:
    raw_ciphertext = base64.b64decode(
        st.session_state.ciphertext
    ).decode("latin1")

    if st.session_state.mode == "Repeating Key (Insecure)":
        keystream = repeating_key_keystream(
            decrypt_key, len(raw_ciphertext)
        )
    else:
        keystream = generated_keystream(
            decrypt_key, len(raw_ciphertext)
        )

    decrypted_text = xor(raw_ciphertext, keystream)
    st.success(decrypted_text)
