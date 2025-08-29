import openai
import pandas as pd
import math
from openai import OpenAI
import streamlit as st  # Add this import for the cache decorator

# Set the model to use
llm_model = "gpt-4o-mini"
SYSTEM_PROMPT = "You are a sentiment scorer. Return float in range [-1,1] representing 'sentiment_score' where -1 is most negative sentiment and 1 is most positive sentiment. Do not include extra text."


def score_review(review: str, api_key: str, model: str = llm_model) -> float:
    """Calls the OpenAI API to score the sentiment of a single review."""
    client = OpenAI(api_key=api_key)  # Pass the key here!
    user_prompt = f"Score sentiment for the following text: {review}"
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
        )
        sentiment_score = response.choices[0].message.content.strip()
        return float(sentiment_score)
    except Exception as e:
        print(f"Could not score review. Error: {e}")
        return 0.0


def score_reviews(df: pd.DataFrame, api_key: str, model: str = llm_model) -> list[float]:
    """Scores sentiment for a DataFrame of reviews."""
    if "review" not in df.columns:
        raise ValueError("DataFrame must contain a 'review' column.")

    reviews = df["review"].astype(str).fillna("").tolist()
    scores = [score_review(r, api_key, model=model) for r in reviews]
    return scores


@st.cache_data(show_spinner="Scoring reviews with LLM...")
def cached_score_reviews(df, api_key, model=llm_model):
    """Cached wrapper for the LLM scoring function."""
    return score_reviews(df, api_key, model=model)
