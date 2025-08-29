from pydantic import BaseModel
import pandas as pd
from pydantic import ValidationError
from typing import Optional


class ReviewModel(BaseModel):
    """
    Columns are PRODUCT,DATE,SUMMARY,SENTIMENT_SCORE,Order ID
    Only validate the fields we care about.
    """
    product: str
    review: str
    sentiment_score: Optional[float] = None # Make score optional
    
    class Config:
        extra = 'ignore'  # Ignore extra fields

def validate_review_df(data: pd.DataFrame) -> pd.DataFrame:
    valid_rows = []
    errors = 0
    # Check if a sentiment_score column was provided for validation
    has_score_column = 'sentiment_score' in data.columns

    for _, row in data.iterrows():
        try:
            record_data = {
                "product": str(row["product"]),
                "review": str(row["review"])
            }
            # If a score column is present, try to validate and include it
            if has_score_column:
                record_data["sentiment_score"] = float(row["sentiment_score"])

            record = ReviewModel(**record_data)
            valid_rows.append(record.model_dump())
        except (ValidationError, ValueError, TypeError, KeyError):
            errors += 1
            
    if valid_rows:
        df = pd.DataFrame(valid_rows)
        # Ensure sentiment_score column is numeric if it exists
        if 'sentiment_score' in df.columns:
            df['sentiment_score'] = pd.to_numeric(df['sentiment_score'], errors='coerce')
        return df
    else:
        return pd.DataFrame()
