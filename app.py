
import streamlit as st
import requests

st.set_page_config(page_title="Language Translation Tool", page_icon="🌍")

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another!")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja"
}

source = st.selectbox("Translate from", list(languages.keys()))
target = st.selectbox("Translate into", list(languages.keys()))

text = st.text_area("Enter text to translate")

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    elif source == target:
        st.warning("Choose different languages.")
    elif len(text.encode("utf-8")) > 500:
        st.warning("Please enter shorter text (maximum 500 bytes).")
    else:
        try:
            response = requests.get(
                "https://api.mymemory.translated.net/get",
                params={
                    "q": text,
                    "langpair": f"{languages[source]}|{languages[target]}"
                },
                timeout=20
            )

            data = response.json()

            if data.get("responseStatus") == 200:
                st.subheader("Translated Text")
                st.success(data["responseData"]["translatedText"])
            else:
                st.error(data.get("responseDetails", "Translation failed."))

        except requests.exceptions.RequestException as e:
            st.error(f"Connection error: {e}")
