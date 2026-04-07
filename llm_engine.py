import os
from dotenv import load_dotenv
from groq import Groq
from prompts import COT_PROMPT, REACT_PROMPT, SELF_REFLECTION_PROMPT

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def call_llm(prompt):

    if not GROQ_API_KEY:
        return "Missing GROQ API key"

    try:

        client = Groq(api_key=GROQ_API_KEY)

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role":"system",
                    "content":"You are a helpful customer support assistant."
                },

                {
                    "role":"user",
                    "content":prompt
                }

            ],

            temperature=0.5,

            max_tokens=400

        )

        return response.choices[0].message.content.strip()

    except Exception as e:

        return f"LLM Error: {str(e)}"



def generate_react_answer(query):

    prompt = REACT_PROMPT.format(query=query)

    return call_llm(prompt)



def generate_cot_answer(query):

    prompt = COT_PROMPT.format(query=query)

    return call_llm(prompt)



def generate_self_reflection_answer(query):

    prompt = SELF_REFLECTION_PROMPT.format(query=query)

    return call_llm(prompt)



def generate_all_answers(query):

    react = generate_react_answer(query)

    cot = generate_cot_answer(query)

    self_reflect = generate_self_reflection_answer(query)

    return {

        "ReAct":react,

        "Chain of Thought":cot,

        "Self Reflection":self_reflect

    }