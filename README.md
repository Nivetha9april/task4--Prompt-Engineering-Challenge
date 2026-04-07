# Customer Support Reasoning Chatbot

A Streamlit chatbot demo that generates customer support answers using three reasoning patterns:

- ReAct ⚙️
- Chain of Thought 🧠
- Self Reflection 🔍

The user can review all three answers and choose the best final response.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the `customer_support_bot` folder with your GROQ API key or OpenAI API key.

For GROQ, the app uses the OpenAI-compatible root URL by default:

```bash
GROQ_API_KEY=your_groq_api_key_here
# Optional if you need a custom endpoint:
# GROQ_API_URL=https://api.groq.com/openai/v1
```

If you prefer OpenAI instead:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

3. Run the app:

```bash
streamlit run app.py
```

## Files

- `app.py` - Streamlit UI and chat session handling
- `llm_engine.py` - LLM request functions and answer generation
- `prompts.py` - Prompt templates for each reasoning pattern
- `requirements.txt` - Python dependencies

## How it works

1. Enter a customer question.
2. Click **Generate Responses**.
3. Review generated answers in expandable sections.
4. Choose the best response and see it displayed as the final answer.
5. Use **Clear chat** to reset history.

## Notes

- This project uses prompt engineering only and does not rely on CSV files, databases, vector stores, or external datasets.
- The LLM is accessed via the OpenAI Chat Completions API using `requests`.
