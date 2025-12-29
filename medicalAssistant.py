import google.generativeai as genai
import streamlit as st
import re
import os
from dotenv import load_dotenv

load_dotenv()

st.title('Medical Assistant Welcomes You...')

def get_model():
    API_KEY = os.getenv("API_KEY")
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel(model_name='gemini-2.5-flash-lite', 
                                  system_instruction="""
                                                    You are a medical assistant chatbot.
                                                    - Provide general medical information only.
                                                    - Do not diagnose.
                                                    - Do not prescribe medicines.
                                                    - Always suggest consulting a doctor.
                                                    - Reply in a paragraph format.
                                                    """
                                )
    return model

user_query = st.text_input("Ask Your Question")

if user_query:
    model = get_model()
    response = response = model.generate_content(user_query)
    text = response.candidates[0].content.parts[0].text
    cleaned_text = re.sub(r'[\*]', '', text)
    st.text(cleaned_text)
