import os
import pandas as pd
import requests
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.1-8b-instant"

def run_ai_engine():
    """
    Unified Engine for Anomaly Detection (Step 3) and Recommendations (Step 4).
    """
    # Step 1: Data Ingestion
    if not os.path.exists('metrics.csv'):
        print("Error: metrics.csv not found. Please run generate_metrics.py first.")
        return

    df = pd.read_csv('metrics.csv')
    metrics_text = df.to_string(index=False)

    # Step 2: Sophisticated Prompt Engineering
    # Combining anomaly detection with SRE-level recommendations
    prompt = f"""
    You are a Senior Site Reliability Engineer (SRE) and Data Architect for a Smart City Traffic project.
    
    TASK:
    1. Identify anomalies in the provided traffic sensor latency metrics.
    2. Analyze the root cause (High Latency/Spike detection).
    3. Provide technical recommendations to remediate these issues in a production environment.
    
    METRICS DATA:
    {metrics_text}
    
    REQUIRED OUTPUT FORMAT:
    ### 1. Anomaly Detection Report
    - [Timestamp]: [Observed Latency] - [Classification: Normal/Spike/Critical]
    
    ### 2. Root Cause Analysis (RCA)
    - Detailed explanation of the high latency anomalies.
    
    ### 3. Engineering Recommendations
    - Infrastructure Scaling (e.g., Kafka Consumers, Spark Executors)
    - Configuration Tuning
    """

    # Step 3: Groq API Call
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system", 
                "content": "You are a world-class Data Engineer and SRE. Provide concise, professional, and actionable insights."
            },
            {
                "role": "user", 
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    try:
        print(f"🚀 Initiating AI Anomaly Engine ({MODEL})...")
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        
        result = response.json()
        output = result['choices'][0]['message']['content']
        
        # Step 4: Persist Results
        print("\n" + "="*50)
        print("AI INSIGHTS GENERATED SUCCESSFULLY")
        print("="*50)
        print(output)
        print("="*50)
        
        with open('ai_insights_report.md', 'w') as f:
            f.write("# Smart City Traffic Intelligence Report\n\n")
            f.write(output)
            
        print("\n✅ Report saved to: ai_insights_report.md")
            
    except Exception as e:
        print(f"❌ Error during AI Engine execution: {e}")

if __name__ == "__main__":
    run_ai_engine()
