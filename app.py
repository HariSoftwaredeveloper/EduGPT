import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load credentials
load_dotenv()

# --- Configuration ---
# Fallback to hardcoded values if .env is missing
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY", "key_api")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "https://francecentral.api.cognitive.microsoft.com/")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview")
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o")

# --- Page Config MUST be the first Streamlit command ---
st.set_page_config(page_title="EduGPT - AI Instructor", page_icon="🎓")

# Initialize LLM
@st.cache_resource
def get_llm():
    return AzureChatOpenAI(
        azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
        openai_api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        temperature=0.7
    )

llm = get_llm()

# --- UI Layout ---
st.title("🎓 EduGPT: Your AI Instructor")
st.markdown("Harnessing AI to revolutionize how people learn.")

# Step 1: Sidebar Setup
with st.sidebar:
    st.header("Step 1: Setup Purpose")
    topic = st.text_input("Enter Topic (e.g., Reinforcement Learning)", "")
    
    st.markdown("---")
    st.write("**Agent Roles:**")
    st.write("- Machine Learning Instructor")
    st.write("- Beginner ML Assistant")

# --- Logic Flow ---
if topic:
    # Step 2: Syllabus Generation
    if "syllabus" not in st.session_state:
        with st.status("Agents are discussing and designing your syllabus...", expanded=True) as status:
            # Simplified CAMEL-inspired interaction
            prompt = f"Design a beginner-friendly syllabus for {topic}. Provide it as a markdown list."
            syllabus_response = llm.invoke([HumanMessage(content=prompt)])
            st.session_state.syllabus = syllabus_response.content
            status.update(label="Syllabus Generated!", state="complete")

    st.subheader("Final Syllabus")
    st.markdown(st.session_state.syllabus)

    st.divider()

    # Step 3: Teaching Phase
    st.subheader("Step 3: Interactive Learning")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about the syllabus"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            teaching_context = f"Syllabus: {st.session_state.syllabus}\n\nUser Question: {prompt}"
            response = llm.invoke([
                SystemMessage(content="You are an adaptive AI instructor. Teach the user based on the syllabus."),
                HumanMessage(content=teaching_context)
            ])
            st.markdown(response.content)
            st.session_state.messages.append({"role": "assistant", "content": response.content})
else:
    st.info("👈 Please enter a topic in the sidebar to start generating your syllabus.")