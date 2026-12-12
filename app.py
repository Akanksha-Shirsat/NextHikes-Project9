
import os
import streamlit as st
from dotenv import load_dotenv
from newsapi import NewsApiClient
from langchain_config import get_llm_chain, DEFAULT_MODEL

def load_css(file_path):
    with open(file_path, "r") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

st.set_page_config(
    page_title="News Research Tool",
    page_icon="📰",
    layout="wide"
)

load_css("styles/style.css")


load_dotenv()


# Initialize session state
defaults = {
    "recent_searches": [],
    "company_input": "",
    "research_result": None,
    "run_research": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Callbacks
def select_recent_search(search):
    st.session_state.company_input = search
    st.session_state.run_research = True


def select_suggestion(suggestion):
    st.session_state.company_input = suggestion
    st.session_state.run_research = True


def trigger_research():
    if (
        st.session_state.research_result
        and st.session_state.company_input.strip()
    ):
        st.session_state.run_research = True


# Available Groq models
model_options = {
    "GPT-OSS 120B (Higher capability)": "openai/gpt-oss-120b",
    "GPT-OSS 20B (Faster and lower cost)": "openai/gpt-oss-20b"
}

default_index = (
    list(model_options.values()).index(DEFAULT_MODEL)
    if DEFAULT_MODEL in model_options.values()
    else 0
)


# Sidebar
with st.sidebar:

    st.title("⚙️ Settings")

    st.subheader("AI Model")

    selected_model = st.selectbox(
        "Select model",
        options=list(model_options.keys()),
        index=default_index
    )

    model_name = model_options[selected_model]

    st.caption(
        "Choose the AI model for generating your research summary."
    )

    st.divider()

    st.subheader("Filters")

    article_count = st.slider(
        "Articles to retrieve",
        min_value=5,
        max_value=20,
        value=5,
        step=5,
        key="article_count",
        on_change=trigger_research
    )

    sort_options = {
        "Newest first": "publishedAt",
        "Most relevant": "relevancy",
        "Most popular": "popularity"
    }

    selected_sort = st.selectbox(
        "Sort articles by",
        options=list(sort_options.keys()),
        key="selected_sort",
        on_change=trigger_research
    )

    sort_by = sort_options[selected_sort]

    st.divider()

    st.subheader("🕒 Recent Searches")

    if st.session_state.recent_searches:

        for index, search in enumerate(
            st.session_state.recent_searches
        ):
            st.button(
                f"🔍 {search}",
                key=f"recent_{index}",
                use_container_width=True,
                on_click=select_recent_search,
                args=(search,)
            )

    else:
        st.caption("Your recent searches will appear here.")


# Main dashboard
st.title("📰 News Research Tool")

st.markdown(
    "### Get AI-powered insights from the latest news."
)

st.write(
    "Search for a company or topic and generate "
    "a structured research summary using Groq AI."
)



# Search form
with st.form("research_form"):

    col1, col2 = st.columns(
        [5, 1],
        vertical_alignment="bottom"
    )

    with col1:
        company = st.text_input(
            "Research query",
            placeholder="e.g. Tata Motors, Reliance Industries...",
            key="company_input"
        )

    with col2:
        research_clicked = st.form_submit_button(
            "Get News",
            type="primary",
            use_container_width=True
        )



# Suggested topics
st.caption("Try searching for:")

suggestions = [
    "AI investments",
    "Electric vehicles",
    "Semiconductors",
    "Reliance Industries"
]

suggestion_cols = st.columns(4)

for index, suggestion in enumerate(suggestions):

    with suggestion_cols[index]:

        st.button(
            suggestion,
            use_container_width=True,
            key=f"suggestion_{index}",
            on_click=select_suggestion,
            args=(suggestion,)
        )


# Decide whether research should run
should_research = (
    research_clicked or st.session_state.run_research
)

if should_research:

    st.session_state.run_research = False

    company = st.session_state.company_input.strip()

    if company:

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

                news_response = newsapi.get_everything(
                    q=company,
                    language="en",
                    sort_by=sort_by,
                    page_size=article_count
                )

            articles = news_response["articles"]

            if articles:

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

                with st.spinner(
                    f"Generating summary using {selected_model}..."
                ):

                    llm_chain = get_llm_chain(model_name)

                    summary = llm_chain.invoke({
                        "query": company,
                        "summaries": news_context
                    })

                st.session_state.research_result = {
                    "company": company,
                    "articles": articles,
                    "summary": summary,
                    "model": selected_model
                }

            else:
                st.session_state.research_result = None
                st.info("No news articles found.")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a company or topic.")


# Display research results
result = st.session_state.research_result

if result:

    st.divider()

    st.subheader(f"Results for '{result['company']}'")

    st.caption(
        f"{len(result['articles'])} articles retrieved | "
        f"Generated using {result['model']}"
    )

    summary_tab, articles_tab = st.tabs([
        "📊 AI Research Summary",
        "📰 News Articles"
    ])

    with summary_tab:

        col1, col2 = st.columns([5, 1])

        with col1:
            st.subheader("Research Summary")

        with col2:

            safe_company = "".join(
                char if char.isalnum() or char in ("-", "_") else "_"
                for char in result["company"]
            )

            st.download_button(
                label="⬇️ Download",
                data=result["summary"],
                file_name=f"{safe_company}_research_summary.txt",
                mime="text/plain",
                use_container_width=True
            )

        st.markdown(result["summary"])

    with articles_tab:

        st.subheader("Retrieved News Articles")

        for index, article in enumerate(
            result["articles"], start=1
        ):

            with st.container(border=True):

                st.markdown(
                    f"**{index}. {article.get('title') or 'Title unavailable'}**"
                )

                source = (
                    (article.get("source") or {}).get("name")
                    or "Unknown source"
                )

                st.caption(
                    f"Source: {source} | "
                    f"Published: {article.get('publishedAt') or 'Unavailable'}"
                )

                st.write(
                    article.get("description")
                    or "No description available."
                )

                url = article.get("url")

                if url:
                    st.markdown(f"[Read Full Article]({url})")
