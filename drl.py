import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

# -----------------------------
# STREAMLIT PAGE
# -----------------------------
st.set_page_config(page_title="Career Guidance Agentic AI", layout="wide")
st.title("🎓 Agentic AI Career Guidance System")

# API KEY
api_key = st.text_input("Enter Gemini API Key", type="password")

# -----------------------------
# LLM SETUP
# -----------------------------
def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.3
    )

# -----------------------------
# AGENT FUNCTIONS
# -----------------------------

# Step 2: Supervisor Agent
def safe_llm(prompt):
    try:
        llm = get_llm()
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error generating response: {str(e)}"
def supervisor_agent(user_input):
    prompt = f"""
    You are the Supervisor Agent in a Career Guidance Agentic AI system.
    Analyze the user's request and decide what information is needed.

    User Query:
    {user_input}

    Identify:
    - interests
    - possible career fields
    """
    llm = get_llm()
    return safe_llm(prompt)


# Step 3A: Interest Analysis Agent
def interest_agent(user_input):
    prompt = f"""
    You are an Interest Analysis Agent.

    Analyze the user's interests from the input and summarize them.

    User Input:
    {user_input}

    Output:
    - Main interests
    - Strength areas
    - Possible Career Domains
    """
    llm = get_llm()
    return llm.invoke(prompt).content


# Step 3B: Career Recommendation Agent
def career_agent(user_input):
    prompt = f"""
    You are a Career Recommendation Agent.

    Based on the user's interests suggest 3 suitable career paths.

    User Input:
    {user_input}

    Provide:
    - Career options
    - Brief explanation
    """
    llm = get_llm()
    return llm.invoke(prompt).content


# Step 3C: Skill Guidance Agent
def skill_agent(user_input):
    prompt = f"""
    You are a Skill Guidance Agent.

    Suggest important skills required for the recommended careers.

    User Input:
    {user_input}

    Provide:
    - Technical skills
    - Soft skills
    """
    llm = get_llm()
    return llm.invoke(prompt).content


# Step 3D: Education Path Agent
def education_agent(user_input):
    prompt = f"""
    You are an Education Path Agent.

    Suggest suitable education paths.

    User Input:
    {user_input}

    Provide:
    - Degrees
    - Certifications
    - Learning platforms
    """
    llm = get_llm()
    return llm.invoke(prompt).content


# -----------------------------
# USER INPUT (Step 1)
# -----------------------------
# -----------------------------
# USER INPUT (Step 1)
# -----------------------------
user_query = st.text_area("Enter your interests, skills, or career question")

if st.button("Get Career Guidance"):

    # Check API key
    if not api_key:
        st.warning("Please enter Gemini API Key")
        st.stop()

    # Validate user input
    if not user_query.strip():
        st.warning("Please enter your interests or career question.")
        st.stop()

    if len(user_query.strip()) < 10:
        st.warning("Please provide more details about your interests or skills.")
        st.stop()

    with st.spinner("Agents are working..."):

        st.write("👑 Supervisor Agent processing...")
        supervisor_result = supervisor_agent(user_query)

        st.write("🔎 Interest Analysis Agent working...")
        interest_result = interest_agent(supervisor_result)

        st.write("💼 Career Recommendation Agent working...")
        career_result = career_agent(interest_result)

        st.write("🧠 Skill Guidance Agent working...")
        skill_result = skill_agent(career_result)

        st.write("🎓 Education Path Agent working...")
        education_result = education_agent(career_result)

        # Step 4: Combine Results
        final_output = f"""
## 📊 Career Guidance Report

### 🔎 Interest Analysis
{interest_result}

---

### 💼 Career Recommendations
{career_result}

---

### 🧠 Skills Required
{skill_result}

---

### 🎓 Education Path
{education_result}
"""

    # Step 5: Display in Streamlit
    st.subheader("Final Career Guidance Report")
    st.markdown(final_output)