from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from app.logger import init_db, log_query

DB_PATH = "vector_db"

app = FastAPI(
    title="NSCLC Treatment AI Assistant",
    description="RAG assistant for NSCLC regulatory and clinical documents",
)

init_db()


def deduplicate_sources(docs):
    seen = set()
    sources = []

    for doc in docs:
        source = doc.metadata.get("source")
        page = doc.metadata.get("page")

        key = (source, page)

        if key not in seen:
            seen.add(key)
            sources.append({"source": source, "page": page})

    return sources


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "NSCLC Treatment AI Assistant is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings,
    )

    docs = db.similarity_search(request.question, k=5)

    context = "\n\n".join(
        [
            f"Source: {doc.metadata.get('source')}, page {doc.metadata.get('page')}\n{doc.page_content}"
            for doc in docs
        ]
    )

    prompt = f"""
You are an AI assistant specialised in oncology regulatory and clinical documents.

Your task is to answer the user's question using ONLY the provided context.

Rules:
- Do not use external knowledge.
- Do not invent information.
- Do not provide medical advice.
- If the answer is not clearly supported by the context, say:
  "The provided documents do not contain enough information to answer this question."
- Write a clear, concise answer.
- Mention the relevant medicine, biomarker, or guideline when applicable.
- Do not include raw citations inside the answer; sources are returned separately.

Context:
{context}

Question:
{request.question}

Answer:
"""

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0,
        base_url="http://host.docker.internal:11434",
    )

    response = llm.invoke(prompt)

    sources = deduplicate_sources(docs)

    model_name = "llama3.2:3b"

    log_query(
        question=request.question,
        answer=response.content,
        model=model_name,
        retrieved_chunks=len(docs),
        sources=sources,
    )

    return {
        "question": request.question,
        "answer": response.content,
        "sources": sources,
        "retrieved_chunks": len(docs),
        "model": model_name,
    }
