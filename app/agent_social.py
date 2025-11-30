import os
from dotenv import load_dotenv
load_dotenv()

# Try importing real LangChain components
try:
    from langchain_community.embeddings import OpenAIEmbeddings
    from langchain_community.chat_models import ChatOpenAI
    from langchain_community.vectorstores import Chroma
    from langchain.chains import RetrievalQA
except Exception:
    # Fallback demo mode
    OpenAIEmbeddings = None
    ChatOpenAI = None
    Chroma = None
    from langchain.chains import RetrievalQA


# --------------------------
#  EMBEDDINGS LOADER
# --------------------------
def get_embedding():
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key and OpenAIEmbeddings:
        return OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=api_key   # ✅ FIXED
        )

    # FALLBACK: Demo embedding
    from langchain.embeddings.fake import FakeEmbeddings
    return FakeEmbeddings(size=1536)


# --------------------------
#  VECTOR DB LOADER
# --------------------------
def get_vectorstore(persist_directory=None):
    persist_directory = persist_directory or os.getenv("SOCIAL_CHROMA_DIR", "social_chroma_db")
    embedding = get_embedding()

    if Chroma is None:
        return None  # Demo mode

    return Chroma(
        persist_directory=persist_directory,
        embedding_function=embedding
    )


# --------------------------
#  AGENT BUILDER
# --------------------------
def get_agent(persist_directory=None):
    vectordb = get_vectorstore(persist_directory)
    retriever = vectordb.as_retriever(search_kwargs={"k": 4}) if vectordb else None

    api_key = os.getenv("OPENAI_API_KEY")

    # REAL LLM available
    if api_key and ChatOpenAI:
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.8,
            openai_api_key=api_key   # ✅ FIXED
        )
    else:
        # DEMO LLM fallback
        from langchain.llms.fake import FakeListLLM
        llm = FakeListLLM(
            responses=["Demo social caption. Add OPENAI_API_KEY for full features."]
        )

    # FULL RAG CHAIN
    if retriever:
        return RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever
        )

    # SIMPLE NON-RAG FALLBACK
    class SimpleSocial:
        def __init__(self, llm):
            self.llm = llm

        def run(self, prompt):
            return "Demo social output: " + (prompt or "no input")

    return SimpleSocial(llm)
