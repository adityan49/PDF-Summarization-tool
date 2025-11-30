import streamlit as st
import os
from back import *

def main():
    st.set_page_config(page_title='PDF Summarizer by Aditya Nandu')
    st.write("Summarize your pdf files in just a few minutes")
    st.divider()

    pdf = st.file_uploader('upload your PDF Document',type='pdf')

    submit = st.button("Generate Summary")

    if submit:
        response = summarizer(pdf)
        st.subheader("Summary of PDF:")
        st.write(response)
if __name__ == '__main__':
    main()