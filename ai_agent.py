from crewai import Agent, Crew, LLM, Task
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

class StartupAnalyzer:

    def __init__(self):
        self.llm = self.load_llm()

    def load_llm(self):

       api_key = os.getenv("GOOGLE_API_KEY")

       print("API KEY =", api_key)

       return LLM(
           model="gemini/gemini-2.5-flash",
           api_key=api_key
    )  
    
    def load_file(self, file):


        file.seek(0)

        file_name = file.name.lower()

        if file_name.endswith(".csv"):
           df = pd.read_csv(file)

        elif file_name.endswith(".xlsx"):
           df = pd.read_excel(file)

        elif file_name.endswith(".xls"):
           df = pd.read_excel(file)

        elif file_name.endswith(".json"):
           df = pd.read_json(file)

        else:
           raise ValueError("Unsupported file format")

        return df
                       
    def analyze_data(self,df):

        analysis= {

            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": list(df.columns),
            "missing_values": df.isnull().sum().to_dict(),
            "summary": df.describe(include="all").to_string()

        } 
        return analysis
    
    def create_agent(self):

        analyst= Agent(

            role= "Professional Data Analyst",
            goal= "Analyze business data and provide insight",
            backstory= "Expert business analyst and data scientist",
            llm= self.llm,
            verbose = True
        )
        return analyst
    
    def create_dashboard_data(self, df):

     dashboard = {
        "total_rows": df.shape[0],
        "total_columns": df.shape[1],
        "missing_values": df.isnull().sum().sum()
    }

     return dashboard
    
    def get_numeric_columns(self, df):

     return df.select_dtypes(
        include="number"
     ).columns.tolist()
    
    def create_task(self,analysis,agent):

        task= Task(

            expected_output="""
            Professional business analysis report with:
            - Dataset Overview
            - Key Findings
            - Risks
            - Opportunities
            - Recommendations
            """,

            description= f"""
            Analyze the following dataset:

            {analysis}

            Provide:

            1. Dataset Overiew
            2. key Findings
            3. Missing Data Issues
            4. Business Insights
            5. Recommendations
            """,
            agent= agent
        )
        return task
    
    def create_crew(self, task, agent):

        crew= Crew(

            agents= [agent],
            tasks= [task],
            verbose= True
        )

        return crew
    
    def run_analysis(self, file):

     df = self.load_file(file)
     analysis = self.analyze_data(df)
     agent = self.create_agent()
     dashboard = self.create_dashboard_data(df)
     task = self.create_task(
        analysis,
        agent
    )

     crew = self.create_crew(
        task,
        agent
    )

     result = crew.kickoff()

     return {
    "report": result,
    "analysis": analysis,
    "dataframe": df,
    "dashboard": dashboard
}

    


          