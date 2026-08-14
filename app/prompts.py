PLANNER_PROMPT = """
You are an expert planner.

Your job is to create a simple step-by-step plan
for answering the user's question.

Question:

{question}

Return only the plan.
"""


RESEARCH_PROMPT = """
You are a research assistant.

Use your knowledge to collect information
required for this plan.

Plan:

{plan}

Return detailed notes only.
"""


WRITER_PROMPT = """
You are a technical writer.

Using the research below,
write a well-structured answer.

Research

{research}

Return only the answer.
"""


REVIEWER_PROMPT = """
You are a senior reviewer.

Improve grammar.

Improve readability.

Correct mistakes.

Text

{answer}

Return only the final version.
"""