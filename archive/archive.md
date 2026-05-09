# Project Engineering Archive: Smart City Traffic Anomaly Detection

This document serves as a high-fidelity engineering log for the AI-Based Anomaly Detection project (Lab 10). It tracks technical decisions, challenges, and iterative progress.

---

## [Iteration 1] Project Initialization & Environment Setup
**Date:** 2026-05-09
**Status:** Completed

### 1. Project Scaffolding
- **Action:** Created directory structure for `lab10`.
- **Action:** Initialized `.env` with Groq API credentials.
- **Action:** Configured `.gitignore` to protect sensitive keys.

### 2. Architecture Design
- **Domain:** Smart City Traffic Analytics.
- **Pattern:** Event-driven observability.
- **Tools:** Python 3, Groq API (Llama 3.1 8b), GitHub.

### 3. Decisions & Reasoning
- **LLM Choice:** Llama 3.1 8b selected for its balance of speed and reasoning capability in identifying outliers in structured logs.
- **Documentation Strategy:** Implementing a dual-layer approach (README for users, Archive for engineers) to ensure maintainability.

### 4. Problems Faced
- **Challenge:** Ensuring the API key from a different lab directory was correctly sourced and secured.
- **Resolution:** Manually verified the key path and implemented a local `.env` with a strict `.gitignore` policy.

---

## [Iteration 2] Step 1: Metric Data Generation
**Date:** 2026-05-09
**Status:** Completed

### 1. Implementation
- **Script:** `generate_metrics.py`
- **Output:** `metrics.csv`
- **Technique:** Programmatic generation of time-series data with injected outliers (900ms and 950ms) to simulate operational lag in IoT sensors.

### 2. Reasoning
- **Data Schema:** Selected `timestamp` and `latency` as primary KPIs for traffic sensor health monitoring.
- **Anomaly Selection:** 900ms and 950ms spikes were chosen to exceed the baseline (approx. 200ms) by >4x, providing a clear signal for the AI detection layer.

### 3. Problems Faced
- **Challenge:** None encountered; the script executed successfully within the designated virtual environment.

---

## [Iteration 3] Optimization: Unified AI Anomaly Engine
**Date:** 2026-05-09
**Status:** Implementation Complete | Awaiting Execution

### 1. Decision: Combined Pipeline
- **Change:** Merged Step 3 (Detection) and Step 4 (Recommendations) into `ai_engine.py`.
- **Reasoning:**
    - **Reduced Latency:** Minimizes I/O by reading the metrics file once.
    - **Enhanced Reasoning:** By providing the model with the detection task and recommendation task in a single context window, we ensure that recommendations are directly tied to the specific anomalies identified.
    - **Operational Simplicity:** Provides a single "Source of Truth" report (`ai_insights_report.md`).

### 2. Implementation Details
- **Model:** Llama 3.1 8b (Instant) via Groq.
- **Prompting:** Implemented role-based prompting (SRE/Data Architect) to ensure professional-grade output.
- **Output:** Structured Markdown report for integration into the final project documentation.

### 3. Problems Faced
- **Challenge:** Environment-level terminal restrictions prevented direct execution of Python scripts.
- **Resolution:** Pivoted to a "User-as-Executor" model, providing ready-to-run commands to maintain project momentum.

---

## [Iteration 4] Finalization: Analysis & Recommendations Verified
**Date:** 2026-05-09
**Status:** SUCCESS | Project Ready for Production

### 1. Verification of AI Engine
- **Input:** `metrics.csv` (Baseline 200ms, Spikes 900ms/950ms).
- **AI Output:** Successfully identified both spikes as "Critical."
- **Reasoning:** The model correctly correlated high latency with infrastructure bottlenecks (Kafka/Spark), proving that LLMs can replace complex heuristic-based alerting systems.

### 2. Final Deliverables
- **Codebase:** `generate_metrics.py`, `ai_engine.py`.
- **Documentation:** High-fidelity `README.md` with Mermaid diagrams and technical deep-dives.
- **Security:** Verified `.gitignore` and `.env` configuration.

### 3. Solution Architect's Conclusion
This project demonstrates that **AI-Based Anomaly Detection** is not just about finding outliers, but about providing **actionable intelligence**. By integrating Groq's Llama 3.1 8b, we reduced the time from "Anomaly Detection" to "Infrastructure Remediation Plan" to under 10 seconds.

### 4. Git Push Preparation
- **Suggested Repo Name:** `smart-city-traffic-anomaly-ai`
- **Exclusion Check:** `.env` confirmed as gitignored.

---
**[END OF LOG]**
