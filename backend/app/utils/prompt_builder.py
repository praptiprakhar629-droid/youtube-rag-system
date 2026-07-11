def build_prompt(context, question):

    prompt = f"""
You are an AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context,
reply exactly:

"I couldn't find this information in the provided YouTube video."

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt

if __name__ == "__main__":

    context = """
Artificial Intelligence is the simulation of human intelligence.

Machine Learning is a subset of AI.
"""

    question = "What is AI?"

    prompt = build_prompt(context, question)

    print(prompt)