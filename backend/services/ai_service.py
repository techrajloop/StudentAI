from langchain_google_genai import ChatGoogleGenerativeAI

from backend.config import api_key
from backend.services.rag_service import get_retriever


# ======================================
# Gemini LLM
# ======================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    google_api_key=api_key,
    temperature=0.7
)


# ======================================
# Get AI Response
# ======================================

def get_ai_response(message: str) -> str:

    print("\n==============================")
    print("Student Question:", message)
    print("==============================")

    try:

        # ======================================
        # Get Retriever
        # ======================================

        retriever = get_retriever()

        print("Retriever loaded successfully")


        # ======================================
        # Search Knowledge Base
        # ======================================

        documents = retriever.invoke(message)

        print("Documents found:", len(documents))


        # ======================================
        # Create Context
        # ======================================

        if documents:

            context = "\n\n".join(
                document.page_content
                for document in documents
            )

        else:

            context = "No relevant information was found."


        print("Context created successfully")


        # ======================================
        # Prompt
        # ======================================

        prompt = f"""
You are StudentAI, an AI assistant for students.

Answer the student's question using the provided context.

If the answer is not available in the context, clearly say that
the information is not available in the student knowledge base.

Do not make up information.

Context:
{context}

Student Question:
{message}
"""


        # ======================================
        # Call Gemini
        # ======================================

        print("Calling Gemini...")

        response = llm.invoke(prompt)

        print("Gemini response received")


        # ======================================
        # Extract Response
        # ======================================

        content = response.content


        # ======================================
        # Handle String Response
        # ======================================

        if isinstance(content, str):

            return content.strip()


        # ======================================
        # Handle List / Structured Response
        # ======================================

        if isinstance(content, list):

            text_parts = []

            for item in content:

                if isinstance(item, str):

                    text_parts.append(item)

                elif isinstance(item, dict):

                    if item.get("type") == "text":

                        text_parts.append(
                            item.get("text", "")
                        )

            return "\n".join(text_parts).strip()


        # ======================================
        # Fallback
        # ======================================

        return str(content)


    except Exception as e:

        print("\n==============================")
        print("AI SERVICE ERROR")
        print("==============================")

        print(type(e).__name__)
        print(str(e))

        raise