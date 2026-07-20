import os
import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

# 1. Configure the Gemini API using your environment variable
# Make sure GEMINI_API_KEY is set in your terminal before running
genai.configure(api_key=os.envior.get("GEMINI_API_KEY"))
# 2. Configure the Streamlit Page Layout``
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")
st.title("📄 AI PDF Resume Analyzer")
st.write("Upload your resume in PDF format to receive an instant, professional HR critique.")

# 3. File Uploader Widget
uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

# 4. Process the File if Uploaded
if uploaded_file is not None:
    st.success("File uploaded successfully!")
    
    # Extract text from the uploaded PDF using pypdf
    reader = PdfReader(uploaded_file)
    resume_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text + "\n"
            
    # 5. Create the Action Button
    if st.button("Analyze Resume"):
        if not resume_text.strip():
            st.error("Could not extract text from the PDF. Please ensure it is not scanned or empty.")
        else:
            # Display a loading spinner while the API works
            with st.spinner("Analyzing your resume with Gemini..."):
                try:
                    # Initialize the Gemini Flash model
                    model = genai.GenerativeModel("gemini-2.5-flash")
                    
                    # Define the AI prompt
                    prompt = (
                        "You are an expert HR Manager and Career Coach. "
                        "Provide a structured, professional critique of the following resume text. "
                        "Highlight key strengths, formatting/impact improvements, and actionable suggestions:\n\n"
                        f"{resume_text}"
                    )
                    
                    # Generate the response
                    response = model.generate_content(prompt)
                    
                    # Display the final HR critique
                    st.markdown("---")
                    st.markdown("## 📊 HR Feedback & Critique")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred during analysis: {e}")