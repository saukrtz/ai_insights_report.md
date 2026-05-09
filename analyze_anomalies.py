import os
import pandas as pd
import requests
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.1-8b-instant"

def analyze_anomalies():
    # Step 1: Read the metrics data
    if not os.path.exists('metrics.csv'):
        print("Error: metrics.csv not found. Please run generate_metrics.py first.")
        return

    df = pd.DataFrame(pd.read_csv('metrics.csv'))
    metrics_text = df.to_string(index=False)

    # Step 2: Construct the AI Prompt
    prompt = f"""
    Identify anomalies in the following traffic analytics metrics. 
    Metrics:
    {metrics_text}
    
    Expected Output:
    - Spike detection (at which timestamps)
    - High latency anomaly analysis
    """

    # Step 3: Call Groq API
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system", 
                "content": "You are a Senior Data Engineer specializing in Smart City Traffic Analytics and Anomaly Detection."
            },
            {
                "role": "user", 
                "content": prompt
            }
        ],
        "temperature": 0.1
    }

    try:
        print(f"Calling Groq API ({MODEL}) for anomaly detection...")
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        
        result = response.json()
        analysis = result['choices'][0]['message']['content']
        
        # Step 4: Output the Analysis
        print("\n--- AI Anomaly Analysis ---")
        print(analysis)
        
        # Save analysis to a file for documentation
        with open('anomaly_analysis.txt', 'w') as f:
            f.write(analysis)
            
    except Exception as e:
        print(f"Error during API call: {e}")

if __name__ == "__main__":
    analyze_anomalies()
