import streamlit as st
import requests

# >>> TU WKLEJ SWÓJ ADRES Z RENDERA <<<
ADRES_API = "https://moje-ai-api.onrender.com"

st.title("🧠 Mózg Daniela - Panel Sterowania")

# Historia czatu
if "messages" not in st.session_state:
    st.session_state.messages = []

# Wyświetlanie wiadomości
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Pole wpisywania
if prompt := st.chat_input("Napisz coś do AI..."):
    # 1. Pokaż co napisał użytkownik
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Wyślij do Twojego serwera w chmurze
    with st.chat_message("assistant"):
        with st.spinner("Serwer myśli..."):
            try:
                # To jest ten moment, gdzie Frontend łączy się z Backendem
                response = requests.post(
                    f"{ADRES_API}/chat",
                    json={"tekst": prompt}
                )

                if response.status_code == 200:
                    odpowiedz = response.json().get("odpowiedz", "Błąd danych")
                    st.markdown(odpowiedz)
                    st.session_state.messages.append({"role": "assistant", "content": odpowiedz})
                else:
                    st.error(f"Błąd serwera: {response.status_code}")

            except Exception as e:
                st.error(f"Błąd połączenia: {e}")