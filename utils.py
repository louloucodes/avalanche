from dotenv import load_dotenv
import os

def load_openai_key():
    """
    Loads the OpenAI API key from the environment variable OPENAI_API_KEY,
    using python-dotenv to read from a .env file if present.

    Returns:
        str or None: The OpenAI API key, or None if not found.
    """
    load_dotenv()
    return os.getenv("OPENAI_API_KEY")

def get_readme_content():
    """Reads and returns the content of the README.md file."""
    try:
        with open("README.MD", "r") as f:
            return f.read()
    except FileNotFoundError:
        return "README.MD file not found. Please make sure the file is in the root directory."
