import os
import streamlit as st
from dotenv import load_dotenv
from newsapi import NewsApiClient
from langchain_config import get_llm_chain, DEFAULT_MODEL

if "recent_searches" not in st.session_state:
    st.session_state.recent_searches = []

if "company_input" not in st.session_state:
    st.session_state.company_input = ""

# Callback for selecting recent searches
def select_recent_search(search):
    st.session_state.company_input = search

load_dotenv()

st.set_page_config(
    page_title="News Research Tool",
    page_icon="📰"
)

st.title("📰 News Research Tool")
st.write("AI-powered news research for equity analysts.")

# Available Groq models
model_options = {
    "GPT-OSS 120B (Higher capability)": "openai/gpt-oss-120b",
    "GPT-OSS 20B (Faster and lower cost)": "openai/gpt-oss-20b"
}

# Select AI model
default_index = list(model_options.values()).index(DEFAULT_MODEL) \
    if DEFAULT_MODEL in model_options.values() else 0

selected_model = st.selectbox(
    "Select AI Model",
    options=list(model_options.keys()),
    index=default_index
)

model_name = model_options[selected_model]

company = st.text_input(
    "Enter a company or topic",
    placeholder="e.g. Tata Motors",
    key="company_input"
)

if st.session_state.recent_searches:

    st.caption("Recent Searches")

    cols = st.columns(3)

    for index, search in enumerate(st.session_state.recent_searches):

        with cols[index % 3]:
            st.button(
                f"🕒 {search}",
                key=f"recent_{index}",
                use_container_width=True,
                on_click=select_recent_search,
                args=(search,)
            )

if st.button("Research"):
    if company.strip():

        if company not in st.session_state.recent_searches:
            st.session_state.recent_searches.insert(0, company)

        st.session_state.recent_searches = (
            st.session_state.recent_searches[:5]
        )

        try:
            newsapi = NewsApiClient(
                api_key=os.getenv("NEWS_API_KEY")
            )

            with st.spinner("Searching news articles..."):
                response = newsapi.get_everything(
                    q=company,
                    language="en",
                    sort_by="relevancy",
                    page_size=5
                )

            articles = response["articles"]

            if articles:

                # Prepare article information for the AI model
                news_context = ""

                for index, article in enumerate(articles, start=1):
                    news_context += f"""
                    Article {index}
                    Title: {article.get('title') or 'Unavailable'}
                    Source: {(article.get('source') or {}).get('name') or 'Unknown source'}
                    Published: {article.get('publishedAt') or 'Unavailable'}
                    Description: {article.get('description') or 'Not available'}
                    URL: {article.get('url') or 'Not available'}
                    """

                with st.spinner(f"Generating summary using {selected_model}..."):

                    llm_chain = get_llm_chain(model_name)

                    response = llm_chain.invoke({
                        "query": company,
                        "summaries": news_context
                    })

                # Summary heading and download button
                col1, col2 = st.columns([5, 1])

                with col1:
                    st.subheader("AI Research Summary")

                with col2:
                    safe_company = "".join(
                        char if char.isalnum() or char in ("-", "_") else "_"
                        for char in company
                    )

                    st.download_button(
                        label="⬇️ Download",
                        data=response,
                        file_name=f"{safe_company}_research_summary.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                # Display summary
                st.markdown(response)

                # Display original news articles
                st.subheader("News Sources")

                for article in articles:
                    st.markdown(f"### {article['title']}")

                    st.write(
                        f"Source: {article['source']['name']}"
                    )

                    st.write(
                        f"Published: {article['publishedAt']}"
                    )

                    st.write(
                        article.get("description")
                        or "No description available."
                    )

                    st.markdown(
                        f"[Read Full Article]({article['url']})"
                    )

                    st.divider()

            else:
                st.info("No news articles found.")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a company or topic.")
