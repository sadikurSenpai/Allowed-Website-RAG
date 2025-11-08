# graph/agent_graph.py
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from src.retrieval.retriever import RestrictedRetriever
from src.prompts.rag_prompt import RAG_PROMPT
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    question: str
    documents: List[Document]
    answer: str

def retrieve(state):
    retriever = RestrictedRetriever()
    docs = retriever.retrieve(state["question"])
    return {"documents": docs}

def generate(state):
    docs = state["documents"]
    if not docs:
        return {"answer": "No data available regarding this."}

    if docs:
        context = "\n\n".join(f"[Source: {d.metadata['source']}]\n{d.page_content}" for d in docs)
    else:
        context = ""
    prompt = RAG_PROMPT.format(context=context, question=state["question"])

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    answer = llm.invoke(prompt).content
    return {"answer": answer}

# Build graph
workflow = StateGraph(AgentState)
workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)

workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

app = workflow.compile()