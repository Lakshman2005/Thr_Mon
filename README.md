# Real-Time Cybersecurity Threat Monitoring System

## Overview
This system provides real-time detection, classification, and visualization of cybersecurity threats using Natural Language Processing (NLP) and Open Source Intelligence (OSINT). It monitors simulated or real data feeds (like Twitter), filters irrelevant noise, and classifies threats into categories such as Phishing, Malware, DDoS, and more.

## Key Features
- **Real-Time Monitoring:** Live feed of detected threats.
- **AI-Powered Classification:** Uses Machine Learning (TF-IDF + SVM by default) to categorize threats.
- **Interactive Dashboard:** Visualizes threat trends, severity distribution, and active sources.
- **MITRE ATT&CK Integration:** Maps threats to known adversary tactics and techniques.
- **Dark Mode UI:** Professional "SecOps" aesthetic built with Next.js and Tailwind CSS.

## Project Structure
- `src/frontend`: Next.js web application (React, Tailwind, Recharts).
- `src/backend`: Python Flask API (Socket.IO, Scikit-learn, Pandas).
  - `app.py`: Main entry point.
  - `threat_classifier.py`: Classification engine.
  - `osint_collector.py`: Data ingestion module.
  - `train_model.py`: Script to train the ML model.

## How to Run the Project

### Prerequisites
- Node.js (v18+)
- Python (v3.9+)

### 1. Backend Setup
Navigate to the backend directory:
```bash
cd src/backend
```

Install Python dependencies:
```bash
pip install -r requirements.txt
```

Run the backend server:
```bash
python app.py
```
*The server will start on `http://localhost:5000`.*

### 2. Frontend Setup
Open a new terminal and navigate to the frontend directory:
```bash
cd src/frontend
```

Install Node dependencies:
```bash
npm install
```

Run the development server:
```bash
npm run dev
```
*The application will be accessible at `http://localhost:3000`.*

## How to Train the Model

You can train the threat classification model with your own dataset or generate synthetic data.

1.  **Prepare Data:**
    - Place your dataset in `src/backend/data/dataset.csv`.
    - The CSV must have two columns: `text` (the threat description) and `category` (the label, e.g., 'Phishing', 'DDoS').

2.  **Run Training Script:**
    ```bash
    cd src/backend
    python train_model.py
    ```
    - If `dataset.csv` exists, it will train on that data.
    - If not, it will generate a synthetic dataset and train on it.

3.  **Verify Model:**
    - The trained model is saved to `src/ml/models/threat_classifier.pkl`.
    - Restart the backend (`python app.py`) to load the new model.

## Usefulness & Applications

### 1. Early Warning System
By monitoring social media and open sources, this system can detect discussions about new vulnerabilities (Zero-Day exploits) or ongoing attacks before they appear in official databases.

### 2. Threat Intelligence Automation
Reduces the manual workload of security analysts by automatically filtering noise and categorizing threats, allowing them to focus on high-priority incidents.

### 3. Incident Response
The dashboard provides a clear, real-time view of the threat landscape, helping organizations respond faster to emerging campaigns like ransomware outbreaks or DDoS attacks.

### 4. Educational Tool
Demonstrates the practical application of NLP and Machine Learning in the cybersecurity domain, suitable for academic projects and training.
