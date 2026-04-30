"""LLM integration for insights and Q&A."""

import os
import json
from typing import Dict, Any, List
from dotenv import load_dotenv
import pandas as pd

load_dotenv()


class LLMHandler:
    """Handles LLM interactions for insights and Q&A."""
    
    def __init__(self):
        self.provider = os.getenv('LLM_PROVIDER', 'groq').lower()
        self.setup_client()
    
    def setup_client(self):
        """Initialize the LLM client based on provider."""
        if self.provider == 'groq':
            try:
                from groq import Groq
                api_key = os.getenv('GROQ_API_KEY')
                if not api_key:
                    raise ValueError("GROQ_API_KEY not found in environment")
                self.client = Groq(api_key=api_key)
                self.model = "llama-3.3-70b-versatile"
            except Exception as e:
                raise Exception(f"Failed to initialize Groq: {e}")
        elif self.provider == 'openai':
            try:
                from openai import OpenAI
                api_key = os.getenv('OPENAI_API_KEY')
                if not api_key:
                    raise ValueError("OPENAI_API_KEY not found in environment")
                self.client = OpenAI(api_key=api_key)
                self.model = "gpt-3.5-turbo"
            except Exception as e:
                raise Exception(f"Failed to initialize OpenAI: {e}")
        else:
            raise ValueError(f"Unknown LLM provider: {self.provider}")
    
    def generate_insights(self, df: pd.DataFrame, column_info: Dict[str, Any]) -> str:
        """Generate insights about the dataset using LLM."""
        
        # Prepare data summary for the LLM
        summary = self._prepare_data_summary(df, column_info)
        
        prompt = f"""Analyze this dataset and provide 5 key insights focusing on patterns, trends, and anomalies:

Dataset Summary:
- Rows: {len(df)}
- Columns: {len(df.columns)}
- Column Names: {', '.join(df.columns.tolist())}

Column Details:
{json.dumps(summary, indent=2, default=str)}

First few rows:
{df.head().to_string()}

Please provide:
1. 5 key insights about the data
2. Notable patterns or trends
3. Any data quality issues
4. Business implications

Format as clear, actionable bullet points."""
        
        return self._call_llm(prompt)
    
    def generate_recommendations(self, df: pd.DataFrame, column_info: Dict[str, Any]) -> str:
        """Generate actionable recommendations based on the data."""
        
        summary = self._prepare_data_summary(df, column_info)
        
        prompt = f"""Based on this dataset analysis, provide strategic recommendations:

Dataset: {len(df)} rows, {len(df.columns)} columns

Columns: {', '.join(df.columns.tolist())}

Data Summary:
{json.dumps(summary, indent=2, default=str)}

Statistical Summary:
{df.describe().to_string()}

Please provide:
1. Top 3 actionable recommendations
2. Priority areas for investigation
3. Suggested next steps for analysis
4. Risk areas to monitor

Format as clear business recommendations."""
        
        return self._call_llm(prompt)
    
    def answer_question(self, question: str, df: pd.DataFrame, column_info: Dict[str, Any]) -> str:
        """Answer a specific question about the dataset."""
        
        # Try to extract relevant data for context
        relevant_data = self._extract_relevant_data(question, df)
        
        prompt = f"""Answer this question about the dataset:

Question: {question}

Dataset Info:
- Rows: {len(df)}
- Columns: {', '.join(df.columns.tolist())}

Column Info:
{json.dumps(column_info, indent=2, default=str)}

Relevant Data Sample:
{relevant_data}

Full Statistical Summary:
{df.describe().to_string()}

Please provide a clear, data-backed answer with specific numbers and percentages where relevant."""
        
        return self._call_llm(prompt)
    
    def generate_dashboard_summary(self, df: pd.DataFrame) -> str:
        """Generate a dashboard summary for the data."""
        
        numeric_cols = df.select_dtypes(include='number').columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        prompt = f"""Create a concise dashboard summary for this dataset:

Overview:
- Total Records: {len(df)}
- Total Fields: {len(df.columns)}
- Numeric Fields: {len(numeric_cols)}
- Categorical Fields: {len(categorical_cols)}

Numeric Columns: {', '.join(numeric_cols[:5])}
Categorical Columns: {', '.join(categorical_cols[:5])}

Key Statistics:
{df.describe().to_string()}

Please provide a concise executive dashboard summary including:
1. Key metrics overview
2. Main data characteristics
3. Data quality score
4. Top 3 data highlights
5. Recommended visualizations

Keep it brief and actionable."""
        
        return self._call_llm(prompt)
    
    def _prepare_data_summary(self, df: pd.DataFrame, column_info: Dict[str, Any]) -> Dict:
        """Prepare a summary of the data for the LLM."""
        numeric_stats = {}
        for col in df.select_dtypes(include='number').columns:
            numeric_stats[col] = {
                'mean': float(df[col].mean()),
                'median': float(df[col].median()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max()),
            }
        
        return {
            'column_info': column_info,
            'numeric_stats': numeric_stats,
            'missing_values': df.isnull().sum().to_dict(),
        }
    
    def _extract_relevant_data(self, question: str, df: pd.DataFrame) -> str:
        """Extract relevant data based on the question."""
        # Simple relevance extraction based on column names
        keywords = question.lower().split()
        relevant_cols = []
        
        for col in df.columns:
            if any(keyword in col.lower() for keyword in keywords):
                relevant_cols.append(col)
        
        if relevant_cols:
            return df[relevant_cols].head(10).to_string()
        else:
            return df.head(10).to_string()
    
    def _call_llm(self, prompt: str) -> str:
        """Call the LLM with the given prompt."""
        try:
            if self.provider == 'groq':
                response = self.client.chat.completions.create(
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    model=self.model,
                    temperature=0.7,
                    max_tokens=2000,
                )
            else:  # OpenAI
                response = self.client.chat.completions.create(
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    model=self.model,
                    temperature=0.7,
                    max_tokens=2000,
                )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"Error calling LLM: {str(e)}"
