# AI Job Description Analyzer

This project is an AI-powered system that automates the extraction and interpretation of key job-related information from job descriptions.

## Features
- **Automatic Skill Classification**: Extracts technical and soft skills using keyword matching.
- **Experience Level Detection**: Classifies roles as Junior, Mid-level, or Senior.
- **AI Insight Generation**: Uses GPT-2 to generate professional job summaries.
- **Analytics Dashboard**: Visualizes skill frequency and experience level distribution.
- **Analysis History**: Keeps track of all analyzed job descriptions.

## Structure
- `preprocessing/`: Text cleaning and normalization.
- `analysis/`: Skill extraction and role analysis logic.
- `generation/`: GPT-2 model integration for insights.
- `app/`: Streamlit web application.
- `data/`: Persistent storage for analysis results.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   streamlit run app/streamlit_app.py
   ```
