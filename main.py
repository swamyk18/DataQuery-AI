import streamlit as st
import pandas as pd

from Data_Analysis import Analysis

st.set_page_config(
    page_title='DataQuery AI',
    page_icon='📊',
    layout='wide'
    )
st.title("📊 AI-Powered Conversational Data Analysis System")
st.write("Upload your CSV file and get AI-powered insights.")

# Upload CSV file

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

print(uploaded_file)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("CSV uploaded successfully!")
    # Dataset overview
    col1, col2 = st.columns(2)

    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])

    # Dataset preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head(10), width="stretch")

    # Enter analysis task
    task_description = st.text_input(
        "Enter your analysis task",
        placeholder="Analyze this dataset and provide insights"
    )

    
    # Analysis
    if st.button("Analyze Dataset", type="primary"):

        if not task_description.strip():
            st.warning("Please enter an analysis task.")

        else:
            with st.spinner("Analyzing dataset..."):
                print('hello_1')
                try:
                    obj = Analysis(df, task_description)
                    result = obj.Analyze_data()

                    st.subheader("AI Analysis Results")
                    st.markdown(result)

                except Exception as e:
                    st.error(f"Analysis failed: {e}")

    
