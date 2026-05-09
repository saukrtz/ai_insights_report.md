# Smart City Traffic Anomaly Detection & AI-Driven Observability

## 1. Project Overview
This project demonstrates a production-grade intelligent observability pipeline designed for **Smart City Traffic Analytics**. It leverages high-frequency IoT sensor metrics and Large Language Models (LLMs) to detect operational anomalies in real-time and provide automated infrastructure remediation strategies.

### 1.1 Business Problem Statement
Modern smart cities rely on thousands of IoT sensors to manage traffic flow. Traditional monitoring tools often rely on static thresholds which fail to account for seasonal variations or complex system interdependencies. This leads to:
- **Alert Fatigue:** Too many false positives during peak traffic.
- **Delayed Incident Response:** Failure to distinguish between "heavy traffic" and "sensor/network failure."
- **Infrastructure Bottlenecks:** Inability to scale Kafka or Spark resources dynamically in response to ingestion spikes.

### 1.2 Objectives
- Automate anomaly detection using **Groq Llama 3.1 8b**.
- Implement a **Medallion Architecture** (Bronze/Silver/Gold) logic for data processing.
- Provide a "Virtual SRE" capability for infrastructure auto-scaling recommendations.

---

## 2. End-to-End Architecture
The system follows a modern event-driven data architecture:

```mermaid
graph TD
    A[IoT Traffic Sensors] -->|JSON Metrics| B[Kafka Ingestion Layer]
    B -->|Streaming| C[Databricks / Spark Structured Streaming]
    C -->|Bronze: Raw| D[Delta Lake Storage]
    C -->|Silver: Cleaned| E[Delta Lake Storage]
    E -->|API Request| F[Groq AI Anomaly Engine]
    F -->|Anomalies & RCA| G[Gold: Insights Layer]
    G -->|Visualization| H[Grafana Dashboard]
    F -->|Actionable Recommendations| I[Infrastructure Scaling/CI-CD]
```

---

## 3. Implementation Workflow

### Step 1: Metric Data Engineering (`generate_metrics.py`)
We simulate a high-velocity stream of traffic latency data.
- **Decision:** Used a programmatic generator to inject specific "poison" data points (e.g., 900ms spikes) to validate the AI's sensitivity.
- **Schema:** `timestamp`, `latency`.

### Step 2: AI-Powered Analysis & Remediation (`ai_engine.py`)
Instead of simple thresholding (`if latency > 500`), we use a **Context-Aware AI Engine**.
- **Model:** Llama 3.1 8b (Instant) via Groq API.
- **Optimization:** Unified Detection and Recommendation steps into a single API call to reduce latency and improve reasoning coherence.

---

## 4. Engineering Analysis (Results)

### 4.1 Detected Anomalies
| Timestamp | Latency (ms) | Severity |
|-----------|--------------|----------|
| 10:02:00  | 900          | Critical |
| 10:05:00  | 950          | Critical |

### 4.2 Root Cause Analysis (RCA)
The AI identified three potential vectors for the observed latency:
1. **Kafka Consumer Lag:** Backlog in ingestion topics.
2. **Spark Executor Overload:** Resource exhaustion in the processing layer.
3. **Network Congestion:** Saturation of the data plane between brokers and workers.

---

## 5. Deployment & Scalability Strategy

### 5.1 Infrastructure as Code (IaC) Recommendations
Based on the AI insights, the following scaling actions are recommended:
- **Kafka:** Increase `num.partitions` to 10 and `replication.factor` to 3 for high availability.
- **Spark:** Scale up to 10 executors with 8GB memory each (`spark.executor.memory=8g`).

### 5.2 CI/CD Integration
The `ai_engine.py` can be integrated as a **Quality Gate** in a Jenkins or GitHub Actions pipeline. If the AI detects a "Critical" anomaly in the staging environment, the deployment to production can be automatically halted.

---

## 6. Security & Governance
- **Credential Management:** API keys are managed via `.env` and strictly excluded from version control via `.gitignore`.
- **Data Privacy:** All sensor data is anonymized before being sent to the AI API.

---

## 7. Future Improvements
- **Online Learning:** Implement a feedback loop where SREs can confirm/reject AI anomalies to fine-tune the prompt.
- **Auto-Remediation:** Integrate the AI output directly with Terraform or Kubernetes operators to perform auto-scaling without human intervention.

---
*Senior Solution Architect: Antigravity AI*
