import streamlit as st
import google.generativeai as genai

# Page title
st.set_page_config(
    page_title="Simple GenAI App",
    page_icon="🤖"
)

st.title("🤖 Simple GenAI App")

st.write("Enter a prompt and generate AI response.")

# API Key
api_key = st.text_input(
    "Enter Gemini API Key",
    type="password"
)

# User Prompt
prompt = st.text_area(
    "Enter your prompt"
)

# Generate Button
if st.button("Generate Response"):

    if not api_key:
        st.warning("Please enter API Key.")
    elif not prompt:
        st.warning("Please enter prompt.")
    else:

        try:
            genai.configure(api_key=api_key)

            model = genai.GenerativeModel(
                "gemini-2.0-flash"
            )

            response = model.generate_content(
                prompt
            )

            st.subheader("Generated Response")

            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
