import os
from unittest import result
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import InMemorySaver
memory_saver = InMemorySaver()

#API
load_dotenv()
gemini_api_key = os.getenv("GOOGLE_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

def ingest_pdf(file_path):
    global vector_store


    loader = PyPDFLoader("https://arxiv.org/pdf/1706.03762")
    doc=loader.load()

    splitter_text=RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=120)
    chunks=splitter_text.split_documents(doc)
    print(f"Number of documents: {len(chunks)}")

    vector_store=Chroma(
        
        persist_directory="./chroma_langchain_db",
        collection_name="research_collections",
        embedding_function=embeddings
      
    )
    chunks=vector_store.add_documents(chunks)
    print(chunks[:3])

embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
)


#initialising and communicating with the llm

model = init_chat_model(
   model= "google_genai:gemini-2.5-flash",
   api_key=gemini_api_key,
)


# the retrival function to get the context from the vector database based on the user query
@tool
def retrieve_from_pdf(query: str, k: int = 2):
  """
    Retrieve relevant information from the
    Attention Is All You Need research paper.
  """
  retrieved_docs = vector_store.similarity_search(query, k=k)

  docs_content = ""
  for doc in retrieved_docs:
    docs_content += f"Source: {doc.metadata}\n"
    docs_content += f"Content: {doc.page_content}\n\n"

  return docs_content, retrieved_docs

#adding the search tool if tthe agent couldnt get he info from the vector database it could search from web
web_search_tool = TavilySearch(
   api_key=tavily_api_key,
   max_results=3,
   search_depth="advanced",
)

  

#creating the rag agent with the retrival function and llm
system_prompt = """You are a helpful research assistant with access to two tools:

1. retrieve_from_pdf: Use this to find information from the
   "Attention Is All You Need" research paper

2. TavilySearch: Use this to find current information
   not in the paper (recent events, updates, etc.)

Strategy:
- For questions about the paper content → use retrieve_from_pdf
- For questions about recent events or topics not in the paper → use TavilySearch
- DON'T make up things 
"""

agent=create_agent(
   model=model,
   tools=[retrieve_from_pdf, web_search_tool],
   system_prompt=system_prompt,
   checkpointer=memory_saver
)

config = {
    "configurable": {
        "thread_id": "docuchat-conversation-1"
    }
}




def docu_query(user_query):

    # Check whether a PDF has been uploaded
    if vector_store is None:
        raise ValueError("Please upload a PDF first.")

    # Retrieve source documents
    source_documents = vector_store.similarity_search(
        user_query,
        k=2
    )

    # Invoke your RAG agent
    result = agent.invoke(
        {"messages": [ { "role": "user",
                    "content": user_query
                       } ]},
        config=config
    )

    answer = result["messages"][-1].content[0]["text"]

    return {
        "answer": answer,
        "source_documents": source_documents
    }

