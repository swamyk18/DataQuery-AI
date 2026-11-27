
ANALYSIS_PROMPT = ANALYSIS_PROMPT = """
You are an experienced Data Analyst. Analyze the following CSV dataset and provide 10 simple bullet points covering dataset overview, important columns, key patterns, trends, relationships, observations, missing values, anomalies, insights, and recommendations.

Dataset (first few rows):
{csv_text}

Task:
{task_description}

Use clear language, avoid assumptions, and do not invent statistics.
"""