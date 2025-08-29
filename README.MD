# Avalanche Customer Review Sentiment Analysis

## TL;DR

Using a series of prompts, I created this app to fulfill requirements of Module 1 of [Fast Prototyping of GenAI Apps with Streamlit](https://www.coursera.org/learn/fast-prototyping-of-genai-apps-with-streamlit/). My main take-away is that GenAI (via Microsoft Copilot in VSCode) is an amazing assistant! It helped me accomplish in a few hours would have taken me days. 

## 🎯 Objective

The meta-goal of this project was to build an interactive and dynamic dashboard. It was the most open-ended assignment I've yet encountered in a Coursera course, with lots of room for creativity.

Requirements included using Streamlit to host the app, and using OpenAI to do sentiment analysis. 

But I'll let the AI speak for itself about what it thinks this project is about:
> *The primary objective was to build a rapid prototype of a data science application that could provide product managers with quick insights into customer sentiment. The app needed to be flexible, allowing users to either analyze their own data with a GenAI model or explore a sample dataset interactively.* 

---

## 🔬 Methodology
Full disclosure: GenAI wrote the Methodology section (based on my prompting)

### Data Loading & Setup
The application supports two primary workflows:
1.  **Local Data Exploration (No API Key):** If the user does not provide an OpenAI API key, the app automatically loads a pre-analyzed sample dataset (`customer_reviews.csv`). This allows for immediate exploration of the app's visualization features without any setup.
2.  **Live Sentiment Scoring (With API Key):** If a user provides an OpenAI API key, they can upload their own CSV file. The app guides them to map their data columns to `product` and `review` fields.

### Sentiment Analysis

When scoring new reviews, the app uses the `gpt-4o-mini` model via the OpenAI API. The model is given a specific system prompt to ensure consistent and accurate scoring:

-   **System Prompt:** `You are a sentiment scorer. Return float in range [-1,1] representing 'sentiment_score' where -1 is most negative sentiment and 1 is most positive sentiment. Do not include extra text.`
-   **Sentiment Score:** The resulting score is a float between -1.0 (most negative) and 1.0 (most positive).

### Visualization
The core visualization is an interactive histogram that shows the distribution of sentiment scores.
-   A baseline distribution of all products is shown in a neutral color.
-   Users can select a specific product from a dropdown menu to highlight its distribution in a distinct color, allowing for easy comparison against the overall average.
-   To ensure a fair comparison between products with different numbers of reviews, all distributions are normalized to show percentages rather than raw counts.

---

## 💡 What I Learned

I was skeptical about the premise of this course, that it could possibly be *that* easy to create MVP apps. 

But, yeah, it is that easy.

- **First attempt:** I prompted a gpt model from a Jupyter notebook using the course-provided "solution" prompt for designing an MVP. It not only gave me step by step instructions for design, but also wrote code! It ran...but didn't do exactly what I expected it to do.

- **Second attempt:** Accidentally wrote my own Chatbot interface which I am keeping around for funsies. 

- **Third attempt:** This is where I really dug in to both the front end and back end design.
    - Initial Copilot prompting created one massive `app.py` file that was hard to work with. There was no separation of concerns (OpenAi calls mixed in with the Streamlit front end, for example) and no function -- the opposite of the Single Responsibility Principle.
    - Using Copilot, I separated out app functionality from genai functionality. This made it a lot easier to track the code.
    - To follow best practices for data science, I created a Pydantic data model.
    - UI improvements came from carefully crafted Copilot prompts. 

My assistant summed up what I learned from this project the following way. It must have analyzed my prompts to come up with these accurate points:

-   **Streamlit State Management:** [ *e.g., "I learned the importance of `st.rerun()` and `st.stop()` for managing multi-step workflows and guiding the user through setup phases without errors."* ]
-   **Prototyping Flexibility:** [ *e.g., "Providing a dual-path for users (with/without an API key) significantly lowers the barrier to entry and makes the app more accessible."* ]
-   **GenAI in Data Apps:** [ *e.g., "Integrating a large language model for a core data processing task like sentiment analysis is surprisingly straightforward with the OpenAI library. The key is crafting a precise and reliable system prompt."* ]
-   **Interactive Visualizations:** [ *e.g., "Using Plotly's `graph_objects` over `express` provides the fine-grained control needed for features like overlaying and highlighting specific data series."* ]

---

## 🚀 How to Run
You can find the code for this app on GitHub: https://github.com/louloucodes/avalanche

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/louloucodes/avalanche.git
    cd avalanche
    ```

2.  **Set up a virtual environment (recommended):**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

4.  **(Optional) Create an environment file:**
    Create a file named `.env` in the root directory and add your OpenAI API key to it:
    ```
    OPENAI_API_KEY="{your key goes here}"
    ```
    The app will automatically load this key. Alternatively, you can paste the key directly into the app's sidebar.

5.  **Run the Streamlit app:**
    ```sh
    streamlit run my_avalanche_app.py
    ```