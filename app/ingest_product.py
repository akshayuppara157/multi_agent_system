import os, argparse
from dotenv import load_dotenv
load_dotenv()

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def load_documents(dirpath):
    docs = []
    for fname in os.listdir(dirpath):
        full = os.path.join(dirpath, fname)
        if fname.lower().endswith('.pdf'):
            loader = PyPDFLoader(full)
        else:
            loader = TextLoader(full, encoding='utf-8')
        docs.extend(loader.load())
    return docs

def build_db(dirpath, persist_dir):
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    docs = load_documents(dirpath)
    chunks = splitter.split_documents(docs)

    embedding = OpenAIEmbeddings(
        model='text-embedding-3-small',
        openai_api_key=os.getenv("OPENAI_API_KEY")   # ✅ FIXED
    )

    chroma = Chroma.from_documents(chunks, embedding, persist_directory=persist_dir)
    chroma.persist()

    print(f'✅ Persisted {len(chunks)} chunks to {persist_dir}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--products_dir', default='app/data/products')
    parser.add_argument('--persist_directory', default=os.getenv('PRODUCT_CHROMA_DIR', 'product_chroma_db'))

    args = parser.parse_args()

    if not os.path.exists(args.products_dir) or not os.listdir(args.products_dir):
        print('❌ No product files found in', args.products_dir)
    else:
        build_db(args.products_dir, args.persist_directory)
