🚀 Multi-Agent AI System
🛒 Product Recommender • 📲 Social Media Content Generator
A lightweight Streamlit-based Multi-Agent AI System built using LangChain, ChromaDB, and OpenAI models.
Reviewers can explore two intelligent agents:

1️⃣ Product Recommendation Agent
Recommends suitable products based on user preferences (budget, category, style, purpose).

2️⃣ Social Media Content Agent
Generates creative captions & content for brands, products, and campaigns.
Both agents use RAG (Retrieval-Augmented Generation) for improved accuracy.

✨ Features
🔍 Product Recommendation Agent (RAG-powered)
📝 Social Media Content Generation Agent (RAG-powered)
📂 Ingestion system to index product catalogs / brand guideline PDFs
🎨 Clean Streamlit UI
⚡ OpenAI GPT-4o-mini & text-embedding-3-small integration
📦 Modular, reviewer-friendly code structure

📁 Project Structure
multi_agent_system
│
├── app/
│   ├── streamlit_app.py
│   ├── agent_product.py
│   ├── agent_social.py
│   ├── ingest_products.py
│   ├── ingest_social.py
│   ├── data/
│       ├── products/
│       └── social/
│
├── requirements.txt
├── README.md
└── .env  (added by reviewer)

🔑 Mandatory Requirement
This project requires an OpenAI API key.
The reviewer must add their own key to run the agents successfully.

🛠 Installation & Setup (Reviewer Steps)
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/multi_agent_system.git
cd multi_agent_system

2️⃣ Create and activate a virtual environment
python -m venv .venv
source .venv/Scripts/activate   # Windows
# OR
source .venv/bin/activate       # Mac/Linux

3️⃣ Install required packages
pip install -r requirements.txt

4️⃣ Add your OpenAI API Key (mandatory)
Create a .env file in the project root:
OPENAI_API_KEY=your_openai_api_key_here

📚 (Optional but Recommended) Ingest Your Own Data
Ingest product data:
Place PDF/TXT files into:
app/data/products/


Run:
python app/ingest_products.py
Ingest social media brand files:

Place files into:
app/data/social/

Run:
python app/ingest_social.py

▶️ Run the Application
From the project root:
streamlit run app/streamlit_app.py
The app will open at:
http://localhost:8501

🌐 Deployment (Optional)
You can deploy this project easily on:
Streamlit Cloud
Railway
Render
Heroku

Steps for Streamlit Cloud:
Push repo to GitHub
Go to https://share.streamlit.io
Connect repository
Set environment variable in Streamlit Cloud:
OPENAI_API_KEY=your_key

Deploy → get a permanent public link

📝 Notes for Reviewers
API key is mandatory; without it, agents will not function.
All embeddings, vector search, and model responses depend on OpenAI services.
Demo mode is intentionally removed to enforce real functionality.