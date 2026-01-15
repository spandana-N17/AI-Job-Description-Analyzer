import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
from preprocessing.text_cleaner import clean_text
from analysis.skill_extractor import extract_skills
from analysis.role_analyzer import analyze_experience
from generation.insight_generator import InsightGenerator

# Page config
st.set_page_config(page_title="AI Job Description Analyzer", layout="wide")

# Initialize session state
if 'history' not in st.session_state:
    st.session_state.history = []
    
# Persistent storage path
HISTORY_FILE = "data/job_analysis_results.json"

def load_data():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_data(data):
    with open(HISTORY_FILE, 'w') as f:
        json.dump(data, f, indent=4)

if not st.session_state.history:
    st.session_state.history = load_data()

@st.cache_resource
def load_model():
    return InsightGenerator()

generator = load_model()

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Job Analysis", "Analytics Dashboard", "History"])

if page == "Job Analysis":
    st.title("📋 Job Description Analysis")
    st.write("Paste a job description below to extract skills, experience requirements, and generate AI insights.")
    
    job_desc = st.text_area("Enter Job Description", height=300)
    
    if st.button("Analyze Job Description"):
        if job_desc.strip():
            with st.spinner("Processing..."):
                # 1. Clean Text
                cleaned = clean_text(job_desc)
                
                # 2. Extract Skills
                skills = extract_skills(cleaned)
                
                # 3. Analyze Experience
                exp_level = analyze_experience(cleaned)
                
                # 4. Generate AI Insight
                insight = generator.generate_insight(job_desc, skills, exp_level)
                
                # Store result
                result = {
                    "id": len(st.session_state.history) + 1,
                    "timestamp": datetime.now().isoformat(),
                    "original_text": job_desc,
                    "technical_skills": skills['technical_skills'],
                    "soft_skills": skills['soft_skills'],
                    "experience_level": exp_level,
                    "insight": insight
                }
                
                st.session_state.history.append(result)
                save_data(st.session_state.history)
                
                # Display results
                st.success("Analysis Complete!")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("🛠 Technical Skills")
                    if result['technical_skills']:
                        st.write(", ".join(result['technical_skills']))
                    else:
                        st.write("None detected")
                        
                    st.subheader("🤝 Soft Skills")
                    if result['soft_skills']:
                        st.write(", ".join(result['soft_skills']))
                    else:
                        st.write("None detected")
                
                with col2:
                    st.subheader("📈 Experience Level")
                    color = "green" if exp_level == "Junior" else "orange" if exp_level == "Mid-level" else "red"
                    st.markdown(f"<h3 style='color:{color}'>{exp_level}</h3>", unsafe_allow_html=True)
                
                st.subheader("💡 AI-Generated Insights")
                st.info(insight)
        else:
            st.error("Please enter a job description.")

elif page == "Analytics Dashboard":
    st.title("📊 Analytics Dashboard")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        # Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Analyzed", len(df))
        
        # Skill counts
        all_tech = [skill for sublist in df['technical_skills'] for skill in sublist]
        tech_counts = pd.Series(all_tech).value_counts()
        
        with col2:
            st.subheader("Skill Frequency")
            if not tech_counts.empty:
                st.bar_chart(tech_counts)
            else:
                st.write("No technical skills found yet.")
                
        with col3:
            st.subheader("Experience Breakdown")
            exp_counts = df['experience_level'].value_counts()
            st.bar_chart(exp_counts)
            
    else:
        st.write("No data available yet. Start by analyzing some job descriptions!")

elif page == "History":
    st.title("🕒 Analysis History")
    
    if st.session_state.history:
        search_query = st.text_input("Search history...")
        
        filtered_history = [
            item for item in st.session_state.history 
            if search_query.lower() in item['original_text'].lower() or search_query.lower() in item['insight'].lower()
        ]
        
        for item in reversed(filtered_history):
            with st.expander(f"ID #{item['id']} - {item['experience_level']} - {item['timestamp'][:16]}"):
                st.write("**Technical Skills:**", ", ".join(item['technical_skills']))
                st.write("**Soft Skills:**", ", ".join(item['soft_skills']))
                st.write("**Insight:**")
                st.info(item['insight'])
                st.write("**Full Text:**")
                st.write(item['original_text'])
    else:
        st.write("No history found.")
