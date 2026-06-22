import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

st.set_page_config(
    page_title="AI Code Generator",
    page_icon="💻"
)

st.title("💻 AI Code Generator")

prompt = st.text_area(
    "Enter your requirement",
    height=150,
    placeholder="Create a React Login Form using Bootstrap"
)

if st.button("Generate Code"):

    if prompt.strip():

        with st.spinner("Generating Code..."):

            try:
                response = client.chat.completions.create(
                    model="deepseek/deepseek-chat-v3",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert software developer. Return clean code with explanation."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response.choices[0].message.content

                st.success("Code Generated Successfully")

                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Enter a prompt first.")