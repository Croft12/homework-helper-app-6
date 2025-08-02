
import streamlit as st
from model import get_answer

st.set_page_config(page_title="Homework Helper", layout="centered")
st.title("📚 Homework Helper")

question = st.text_area("Enter your assignment question below:", height=150)

if st.button("Get Answer"):
    if question.strip():
        with st.spinner("Thinking..."):
            answer = get_answer(question)
            st.success("Here's the answer:")
            st.write(answer)
    else:
        st.warning("Please enter a question.")
