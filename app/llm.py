
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

client = genai.Client(api_key=api_key)


def contextualize_question(question, chat_history):
    """
    Convert a follow-up question into a standalone question
    using the previous conversation.
    """

    if not chat_history:
        return question

    history_text = ""

    for message in chat_history[-6:]:
        role = message["role"].upper()
        content = message["content"]

        history_text += f"\n{role}: {content}\n"

    prompt = f"""
You are a question contextualization assistant.

Your task is to convert the latest user question into
a standalone question using the conversation history.

Instructions:
1. Resolve references such as "it", "they", "that",
   "the second one", and "its".
2. Preserve the user's original intent.
3. Do not answer the question.
4. Do not add unrelated information.
5. If the question is already standalone, return it unchanged.
6. Return only the rewritten question.

CONVERSATION HISTORY:
{history_text}

LATEST USER QUESTION:
{question}

STANDALONE QUESTION:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        return question

    return response.text.strip()


def generate_answer(question, context, chat_history=None):
    """
    Generate a document-grounded answer using retrieved context
    and recent conversation history.
    """

    history_text = ""

    if chat_history:
        for message in chat_history[-6:]:
            role = message["role"].upper()
            content = message["content"]

            history_text += f"\n{role}: {content}\n"

    prompt = f"""
You are an accurate Intelligent Document Assistant.

Your task is to answer the user's question using
ONLY the supplied document context.

IMPORTANT INSTRUCTIONS:

1. Use only information supported by the document context.
2. Read all supplied context before answering.
3. Include all relevant topics and subtopics.
4. Preserve the document's original terminology.
5. Organize answers using clear headings and bullet points.
6. Include source document names and page numbers.
7. Do not invent facts or unsupported explanations.
8. If the context is insufficient, clearly state that.
9. Use conversation history only to understand the user's intent.
10. Never use previous AI answers as evidence when the
    retrieved document context does not support a claim.

CONVERSATION HISTORY:
{history_text}

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Provide a complete, structured and document-grounded answer.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text
