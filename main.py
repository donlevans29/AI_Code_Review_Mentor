import streamlit as st
import openai

st.title("AI Code Review Mentor")

code = st.text_area("Paste your Python code here:", height=300)

if st.button("Review My Code"):
    with st.spinner("Reviewing your code..."):
        prompt = f"Review this Python code and give feedback:\n\n{code}"
        response = openai.ChatCompletion.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        st.subheader("AI Feedback:")
        st.write(response.choices[0].message.content)
        st.success("Review complete!")