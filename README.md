# 🎓 EduGPT - AI Instructor

An intelligent AI-powered educational platform that generates personalized learning syllabi and provides interactive teaching experiences using Azure OpenAI and LangChain.

## ✨ Features

- **Dynamic Syllabus Generation**: Automatically generates beginner-friendly syllabi for any topic
- **Interactive Learning**: Chat-based interface for asking questions and learning
- **Azure OpenAI Integration**: Leverages GPT-4 for high-quality educational content
- **Streamlit UI**: Clean, modern web interface for seamless user experience
- **CAMEL-inspired Architecture**: Multi-agent approach for educational content creation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Azure OpenAI API credentials
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/EduGPT.git
   cd EduGPT
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   AZURE_OPENAI_API_KEY=your_azure_openai_api_key
   AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-12-01-preview
   AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

The application will open in your browser at `http://localhost:8501`

## 📋 Usage

### Step 1: Setup Purpose
- Enter any topic you want to learn about in the sidebar (e.g., "Reinforcement Learning", "Machine Learning", "Data Science")
- The system will automatically generate a comprehensive syllabus

### Step 2: Review Syllabus
- View the AI-generated syllabus tailored to your topic
- The syllabus is designed to be beginner-friendly and comprehensive

### Step 3: Interactive Learning
- Ask questions about the syllabus content
- Get detailed explanations and guidance from the AI instructor
- Build your knowledge through conversational learning

## 🏗️ Architecture

### Core Components

- **`app.py`**: Main Streamlit application with UI and logic
- **`agents.py`**: CAMEL-inspired agent classes for educational interactions
- **`.env`**: Environment variables for Azure OpenAI configuration
- **`requirements.txt`**: Python dependencies

### Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **AI/ML**: Azure OpenAI (GPT-4), LangChain
- **Environment**: Python-dotenv

### Agent System

The project uses a simplified CAMEL-inspired approach with:
- **Machine Learning Instructor**: Generates educational content and syllabi
- **Beginner ML Assistant**: Provides adaptive teaching based on user questions

## 🔧 Configuration

### Azure OpenAI Setup

1. Create an Azure OpenAI resource in the Azure Portal
2. Deploy a GPT-4 model
3. Copy your API key, endpoint, and deployment name
4. Add them to your `.env` file

### Customization

You can modify the following:
- **Temperature**: Adjust creativity in `app.py` (line 28)
- **System prompts**: Customize teaching behavior in the conversation logic
- **UI styling**: Modify Streamlit components in `app.py`

## 📦 Dependencies

```
streamlit>=1.54.0
langchain>=1.2.10
langchain-openai>=1.1.10
python-dotenv>=1.2.1
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the powerful LLM framework
- [Streamlit](https://streamlit.io/) for the amazing web app framework
- [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service/) for providing the GPT-4 API
- CAMEL (Communicative Agents for Mind Exploration and Learning) for the architectural inspiration

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/EduGPT/issues) page
2. Create a new issue with detailed information
3. Join our discussions for community support

## 🔮 Future Enhancements

- [ ] Multi-language support
- [ ] Progress tracking and user profiles
- [ ] Advanced assessment and quiz features
- [ ] Integration with learning management systems
- [ ] Voice interaction capabilities
- [ ] Collaborative learning features

---

**Made with ❤️ for the future of education**
