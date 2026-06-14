import streamlit as st

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="Athiya Taj | Portfolio",
    page_icon="💻",
    layout="wide"
)

# -----------------------
# SIDEBAR
# -----------------------
st.sidebar.title("👩‍💻 Athiya Taj")

st.sidebar.markdown("""
### Aspiring Data Scientist

📊 Machine Learning

🤖 NLP & Generative AI

🐍 Python Developer

📈 Data Analytics
""")

st.sidebar.markdown("---")

st.sidebar.info("""
Passionate about building data-driven solutions
and solving real-world business problems using AI.
""")

# -----------------------
# HERO SECTION
# -----------------------
st.title("👩‍💻 Athiya Taj")

st.markdown("""
## Aspiring Data Scientist | Machine Learning Engineer | NLP Enthusiast
""")

st.write("""
I am a Data Science enthusiast with practical experience in Machine Learning,
Natural Language Processing, Predictive Analytics, and Generative AI.

My objective is to leverage data and AI technologies to develop intelligent
solutions that create real-world impact.
""")

# -----------------------
# METRICS
# -----------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Projects", "3+")

with col2:
    st.metric("Internships", "3")

with col3:
    st.metric("Core Skills", "10+")

st.divider()

# -----------------------
# ABOUT
# -----------------------
st.header("🙋 About Me")

st.write("""
Bachelor of Engineering (Electronics & Communication Engineering) graduate with
hands-on experience in Data Science, Machine Learning, and Artificial Intelligence.

Through internships and project-based learning, I have developed expertise in:

✅ Data Cleaning & Preprocessing

✅ Exploratory Data Analysis (EDA)

✅ Machine Learning Model Development

✅ NLP & Text Analytics

✅ Retrieval-Augmented Generation (RAG)

✅ Data Visualization & Reporting

I enjoy transforming raw data into actionable insights and continuously
learning emerging AI technologies.
""")

st.divider()

# -----------------------
# SKILLS
# -----------------------
st.header("🛠 Technical Skills")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Programming")
    st.success("Python")
    st.success("SQL")

with col2:
    st.subheader("Data Science")
    st.success("Pandas")
    st.success("NumPy")
    st.success("Scikit-Learn")
    st.success("XGBoost")

with col3:
    st.subheader("AI & Tools")
    st.success("NLP")
    st.success("LangChain")
    st.success("Hugging Face")
    st.success("Tableau")
    st.success("Git & GitHub")

st.divider()

# -----------------------
# PROJECTS
# -----------------------
st.header("📂 Featured Projects")

with st.expander("📰 Online Fake News Detection System"):
    st.write("""
    Developed a machine learning model to classify
    news articles as Real or Fake using NLP techniques.

    Technologies:
    - Python
    - Pandas
    - Scikit-Learn
    - TF-IDF
    - Logistic Regression

    Highlights:
    - Data Cleaning
    - Text Preprocessing
    - Feature Extraction
    - Model Evaluation
    - 92% Accuracy
    """)

with st.expander("🎥 YouTube Question Answering System (RAG)"):
    st.write("""
    Built a Retrieval-Augmented Generation application
    capable of answering questions from YouTube transcripts.

    Technologies:
    - Python
    - LangChain
    - Hugging Face
    - LLMs

    Highlights:
    - Context-Aware Retrieval
    - Vector Embeddings
    - Similarity Search
    - Question Answering
    """)

with st.expander("⚙️ Machine Failure Prediction"):
    st.write("""
    Developed a predictive maintenance solution
    using industrial sensor data.

    Technologies:
    - Python
    - XGBoost
    - Pandas
    - NumPy

    Highlights:
    - Feature Engineering
    - Hyperparameter Tuning
    - Predictive Analytics
    - Failure Detection
    """)

st.divider()

# -----------------------
# EXPERIENCE
# -----------------------
st.header("💼 Internship Experience")

st.subheader("Data Science Intern | 9Globes Technologies")

st.write("""
• Data Cleaning and Preprocessing

• Exploratory Data Analysis

• Machine Learning Model Development

• Data Visualization and Reporting
""")

st.subheader("Data Science & Tableau Intern | Teragon Edtech")

st.write("""
• Dashboard Development

• Data Analysis

• Tableau Reporting

• Business Insights
""")

st.subheader("Embedded C Intern | ADVI Group Technologies")

st.write("""
• Embedded Application Development

• Hardware-Software Integration

• Embedded C Programming
""")

st.divider()

# -----------------------
# EDUCATION
# -----------------------
st.header("🎓 Education")

st.info("""
Bachelor of Engineering (ECE)

Government Engineering College, Hassan

2021 – 2025
""")

st.divider()

# -----------------------
# CONTACT
# -----------------------
st.header("📞 Contact")

col1, col2 = st.columns(2)

with col1:
    st.write("📧 Email")
    st.write("athiyataj9@gmail.com")

    st.write("📍 Location")
    st.write("Bengaluru, India")

with col2:
    st.write("🔗 LinkedIn")
    st.write("linkedin.com/in/athiya-taj-a17416394")

    st.write("🐙 GitHub")
    st.write("github.com/athiyataj21-tech")

st.divider()

st.markdown(
    """
    <div style='text-align:center'>
    © 2026 Athiya Taj | Data Science Portfolio
    </div>
    """,
    unsafe_allow_html=True
)

