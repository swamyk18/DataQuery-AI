# 📊  DataQueryAI

An AI-powered conversational data analysis app. Upload a CSV file, describe what you want to know in plain English, and get AI-generated insights about your data.

## 🔗 Live Demo

👉 **[Try DataQueryAI here](https://dataquery-ai21.streamlit.app/)**

## ✨ Features

- Upload any CSV file
- Instant dataset overview (total rows and columns)
- Preview of the first 10 rows
- Ask analysis questions in natural language
- AI-generated insights displayed in the app
- Simple, clean Streamlit interface

## Tech Stack

- Python
- Streamlit
- Pandas
- LLM-based analysis (via the `Analysis` class in `Data_Analysis.py`)

## Project Structure

```
DataQueryAI/
├── app.py              # Streamlit UI
├── Data_Analysis.py    # Analysis class (AI logic)
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/<your-username>/DataQueryAI.git
cd DataQueryAI
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Add your API key (if your analysis module needs one), for example in a `.env` file:

```
API_KEY=your_api_key_here
```

## Usage

Run the app:

```bash
streamlit run app.py
```

Then:

1. Upload a CSV file
2. Review the dataset overview and preview
3. Type your analysis task, e.g. *"Show the top 5 products by sales"* or *"Analyze this dataset and provide insights"*
4. Click **Analyze Dataset** to see the AI results

## Example Tasks

- Analyze this dataset and provide insights
- Which columns have missing values?
- What are the key trends in this data?
- Find correlations between numeric columns

## Future Improvements

- Chat-style follow-up questions
- Auto-generated charts and visualizations
- Support for Excel and other file formats
- Download analysis reports

## Author

Swamy Kummari
