
from groq import Groq
from dotenv import load_dotenv
import os
import pandas as pd
from prompts import ANALYSIS_PROMPT
import streamlit as st

load_dotenv()
path = os.getenv("CSV_FILE_PATH")

class Analysis:

    # Constructor
    def __init__(self, csv_file, task_description):

        self.api_key = os.getenv('GROQ_API_KEY')
        self.client = Groq(api_key=st.secrets["GROQ_API_KEY"])

        self.csv_file= csv_file
        self.task = task_description

    # Function 1: Load CSV
    def Load_csv(self):
        print("Loading CSV...")
        # df = pd.read_csv(self.csv_file)
        sample = self.csv_file.head(50)
        print("CSV loaded successfully!")
        return sample.to_csv(index=False)

    # Function 2: Create prompt
    def creating_Analysis_prompt(self, csv_text):
        prompt = ANALYSIS_PROMPT.format(
            csv_text=csv_text,
            task_description=self.task
        )
        return prompt
        
    # Function 3: Analyze data

    def Analyze_data(self):

        # Calling Function 1
        csv_file = self.Load_csv()

        # Calling Function 2
        prompt = self.creating_Analysis_prompt(csv_file)
        
        # Send prompt to Groq API
        
        response = self.client.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=[
                {'role': 'user', 'content': prompt}
            ],
            reasoning_effort="low",
            max_completion_tokens=8192,
            include_reasoning=False
        )
        answer = response.choices[0].message.content
        if not answer:
            print("No final answer generated.")
            print("Finish reason:", response.choices[0].finish_reason)
            return "Analysis could not be generated."

        return answer


# Main program
# path = path
# task = 'Give me the simple insights'
# obj = Analysis(path, task)

# result = obj.Analyze_data()
# print("AI Response:")
# print(result)
