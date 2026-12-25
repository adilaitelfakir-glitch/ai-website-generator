import streamlit as st
import requests

st.set_page_config(
    page_title="AI Website Generator",
    page_icon="🌐"
)

st.title("AI HTML5 / CSS3 Generator")
st.write("Create a website using Artificial Intelligence.")

prompt = st.text_area(
    "Describe your website:",
    placeholder="Create a simple clothing store"
)

if st.button("Generate Website"):
    if not prompt.strip():
        st.warning("Please describe your website first.")

    else:
        with st.spinner("Generating your website..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "qwen2.5-coder:7b",
                        "prompt": (
                            "Create a simple HTML5 webpage "
                            "with inline CSS. Return only HTML. "
                            "Request: " + prompt
                        ),
                        "stream": False,
                        "options": {
                            "num_predict": 500,
                            "temperature": 0.2
                        }
                    },
                    timeout=600
                )

                response.raise_for_status()

                html_code = response.json()["response"]

                st.success("Website generated!")

                st.code(html_code, language="html")

                st.download_button(
                    "Download HTML",
                    html_code,
                    file_name="index.html",
                    mime="text/html"
                )

                st.subheader("Website Preview")

                st.components.v1.html(
                    html_code,
                    height=600,
                    scrolling=True
                )

            except Exception as e:
                st.error(f"Error: {e}")