import pandas as pd
import os

def generate_metrics():
    """
    Generates a synthetic dataset for traffic sensor metrics including specific anomalies.
    """
    data = {
        'timestamp': [
            '2026-05-09 10:00:00',
            '2026-05-09 10:01:00',
            '2026-05-09 10:02:00',
            '2026-05-09 10:03:00',
            '2026-05-09 10:04:00',
            '2026-05-09 10:05:00'
        ],
        'latency': [200, 210, 900, 195, 205, 950]
    }
    
    df = pd.DataFrame(data)
    
    # Define output path
    output_path = 'metrics.csv'
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Successfully generated metrics dataset at {output_path}")
    print(df.to_string(index=False))

if __name__ == "__main__":
    generate_metrics()
