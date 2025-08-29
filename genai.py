import openai
import pandas as pd
import math
from openai import OpenAI

# Set the model to use
llm_model = "gpt-4o-mini"
SYSTEM_PROMPT = "You are a sentiment scorer. Return float in range [-1,1] representing 'sentiment_score' where -1 is most negative sentiment and 1 is most positive sentiment. Do not include extra text."


def score_review(review, api_key, model=llm_model):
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
        try:
            return float(sentiment_score)
        except ValueError:
            print(f"Could not convert sentiment score to float: {sentiment_score}")
            return 0.0
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        return 0.0

def score_reviews(df:pd.DataFrame, 
                  api_key:str, 
                  batch_size:int=20, 
                  model:str=llm_model)->pd.Series:
    reviews = df['review'].astype(str).fillna("").tolist()
    scores = []
    total = len(reviews)
    num_batches = math.ceil(total / batch_size)
    if total == 0:
        return []

    for i in range(num_batches):
        start = i * batch_size
        end = min(start + batch_size, total)
        for t in reviews[start:end]:
            score = score_review(t, api_key, model=model)
            scores.append(score)
    return pd.Series(scores, index=df.index)
