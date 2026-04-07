import streamlit as st
from quantum_crypto import encrypt_message, decrypt_message

st.title("🔐 Quantum Random Encryption Demo")

message = st.text_input("Enter message to encrypt")

if st.button("Encrypt"):
    encrypted, key, binary = encrypt_message(message)

    st.subheader("Results")
    st.write("Binary Message:", binary)
    st.write("Quantum Key:", key)
    st.write("Encrypted:", encrypted)

    decrypted = decrypt_message(encrypted, key)
    st.write("Decrypted:", decrypted)