# Building a News Research Tool Using Groq

## 1. Project Overview

The **News Research Tool Using Groq** is an AI-powered news research application developed using LangChain, Groq API, NewsAPI, and Streamlit.

The application is designed to assist equity research analysts in retrieving relevant company-related news and generating structured, AI-powered research summaries.

It retrieves news article metadata through NewsAPI and uses a Groq-powered Large Language Model (LLM), integrated through LangChain, to analyze the available information and generate grounded research reports.

The generated reports help users understand key news developments, possible business and market implications, and potential risks and concerns based on the retrieved articles.

## 2. Project Objectives

- Retrieve relevant news articles based on a company name or research topic.
- Generate AI-powered research summaries using Groq LLMs.
- Provide structured insights from retrieved news articles.
- Help equity research analysts understand important news developments.
- Allow users to select different AI models for summary generation.
- Provide an option to download generated research summaries.
- Maintain recent search history for convenient access to previously searched topics.

## 3. Features

### 3.1 News Retrieval

- Fetches company-related and topic-related news using NewsAPI.
- Retrieves article metadata, including title, source, publication date, description, and URL.
- Displays the original article links for further reading.

### 3.2 AI-Powered Research Summary

- Uses LangChain to prepare and execute the research prompt.
- Uses Groq API to generate AI-powered research summaries.
- Generates structured reports with the following sections:
  - Executive Summary
  - Key News Developments
  - Possible Business and Market Implications
  - Risks and Concerns
- Uses instructions to keep the generated report grounded in the information provided by the retrieved articles.

### 3.3 Model Selection

Allows users to choose between two Groq-supported models:

- GPT-OSS 120B
- GPT-OSS 20B

Users can select their preferred model before generating the research summary.

### 3.4 Summary Export

- Allows users to download the generated AI research summary.
- Exports the report as a `.txt` file.
- Uses the company or topic name in the downloaded filename.

### 3.5 Recent Search History

- Maintains a list of the five most recent unique searches during the active application session.
- Allows users to click a previous search to automatically populate the search input field.
- Helps users quickly revisit previously searched companies and topics.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface and application development |
| LangChain | Prompt management and LLM workflow integration |
| Groq API | AI-powered research summary generation |
| NewsAPI | Retrieval of news article metadata |
| python-dotenv | Secure management of environment variables |

## 5. Application Workflow

1. The user enters a company name or research topic in the Streamlit application.
2. The user selects a Groq model.
3. NewsAPI retrieves relevant news article metadata.
4. The retrieved article information is prepared as context for the research prompt.
5. LangChain formats the prompt and passes it to the selected Groq model.
6. Groq processes the provided information and generates a structured research summary.
7. Streamlit displays the generated report along with the original news articles.
8. The user can download the research summary or revisit previous searches using Recent Searches.

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Groq API key
- NewsAPI API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/Akanksha-Shirsat/NextHikes-Project9.git
```

Navigate to the project directory:

```bash
cd NextHikes-Project9
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Environment Configuration

Create a `.env` file in the project root directory and configure the following environment variables:

```env
GROQ_API_KEY=your_groq_api_key
NEWS_API_KEY=your_newsapi_key
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder values with your actual API keys.

- **GROQ_API_KEY:** Used to authenticate requests to the Groq API.
- **NEWS_API_KEY:** Used to retrieve news articles through NewsAPI.
- **GROQ_MODEL:** Specifies the default Groq model selected when the application starts.

**Note:** Never share or upload your actual API keys to GitHub. The `.env` file is excluded using `.gitignore`.

## 8. Running the Application

After installing the dependencies and configuring the environment variables, run the following command:

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

Enter a company name or research topic, select an AI model, and click the Research button to generate the research summary.

## 9. Limitations

- The availability and historical coverage of news articles depend on the NewsAPI subscription plan.
- The quality and completeness of generated summaries depend on the information available in the retrieved article metadata.
- The application uses article titles and descriptions as research context; it does not independently retrieve and analyze the full text of every linked article.
- Recent Search History is maintained only during the active application session.
- Groq model availability and usage limits depend on the user's Groq account and API plan.

## 10. Future Enhancements

- Historical news analysis with extended date-range support.
- Sentiment analysis of retrieved news articles.
- Additional research and visualization capabilities.

## 11. Conclusion

The project demonstrates the integration of NewsAPI, LangChain, Groq API, and Streamlit to build an AI-powered news research application.

By combining news retrieval with Large Language Model capabilities, the application generates structured, information-grounded research summaries that can help equity research analysts review company-related news more efficiently.