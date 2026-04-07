"""Prompt templates for the Customer Support Reasoning Chatbot."""

REACT_PROMPT = """
You are a customer support assistant.

Question:
{query}

Follow:
Thought:
Understand the issue.
Action:
Decide solution.
Observation:
Available knowledge.
Final Answer:
Professional response.
"""

COT_PROMPT = """
Break problem:
1 Intent
2 Problem type
3 Required info
4 Resolution steps
5 Final answer

Question:
{query}
"""

SELF_REFLECTION_PROMPT = """
Generate answer.

Then evaluate:
Check correctness.
Check completeness.
Improve answer.
Return improved answer.

Question:
{query}
"""
