from dotenv import load_dotenv
import os
import string



def load_openai_key():
    """
    Loads the OpenAI API key from the environment variable OPENAI_API_KEY,
    using python-dotenv to read from a .env file if present.

    Returns:
        str or None: The OpenAI API key, or None if not found.
    """
    load_dotenv()
    return os.getenv("OPENAI_API_KEY")
