from app.retriever import retrieve
from app.query_decomposer import decompose_query
from app.context_aggregator import aggregate_contexts
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="tinyllama:latest")

def answer_question(question: str):
    print("\n🔹 Original Question:", question)

    sub_questions = decompose_query(question)
    print("🔹 Decomposed into:")
    for sq in sub_questions:
        print("   -", sq)

    retrieved_per_subq = []
    for sq in sub_questions:
        docs = retrieve(sq)
        print(f"\n📄 Retrieved for '{sq}': {len(docs)} chunks")
        retrieved_per_subq.append(docs)

    context = aggregate_contexts(retrieved_per_subq)
    print("\n🧩 Aggregated context length:", len(context))

    prompt = f"""
    You are a research assistant.
    Answer ONLY using the context below.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    return llm.invoke(prompt)
