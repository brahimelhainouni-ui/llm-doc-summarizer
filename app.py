from openai import OpenAIError
import streamlit as st

from main import clean_adoc_text, summarize


st.title("AsciiDoc Summarizer")

st.write("Upload an AsciiDoc file and get an AI-generated summary.")


uploaded_file = st.file_uploader(
    "Choose an AsciiDoc file",
    type=["adoc"]
)


if uploaded_file is not None:
    st.success(f"File uploaded: {uploaded_file.name}")

    if st.button("Summarize"):

        try:
            document_text = uploaded_file.getvalue().decode("utf-8-sig")
            cleaned_text = clean_adoc_text(document_text)
            with st.spinner("Creating summary..."):
                summary = summarize(cleaned_text)
        except UnicodeDecodeError:
            st.error("Please save your AsciiDoc file as UTF-8 and upload it again.")
            st.stop()
        except ValueError as error:
            st.error(str(error))
            st.stop()
        except OpenAIError:
            st.error("Summary unavailable. Check your API key, connection and API quota.")
            st.stop()

        st.subheader("Summary")
        st.write(summary)

        st.download_button(
            label="Download Summary",
            data=summary,
            file_name="summary.txt",
            mime="text/plain"
        )
