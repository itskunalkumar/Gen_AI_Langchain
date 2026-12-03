<div align="center">

<img src="assets/hero.svg" alt="Gen AI with LangChain" width="100%">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FF9D00?style=for-the-badge&logo=huggingface&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=lightning&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**A step-by-step collection of LangChain examples, from a single model call to retrieval-augmented generation and agents.**

[Learning Path](#-learning-path) • [Modules](#-modules) • [RAG Chatbot](#-youtube-rag-chatbot) • [Quick Start](#-quick-start) • [About Me](#-about-me)

</div>

---

## 🧭 Learning Path

<img src="assets/roadmap.svg" alt="12-module learning path" width="100%">

## 📦 Modules

| # | Module | What's inside |
|:-:|:--|:--|
| `01` | [**LLM Models**](1_LangChain%20Models) | LLMs and chat models (OpenAI, Anthropic, Google, Hugging Face API and local), embeddings, document similarity |
| `02` | [**Prompts**](2_Prompts%20in%20Langchain) | Prompt templates, a chatbot with message history, a Streamlit research-paper summarizer |
| `03` | [**Structured Output**](3_Structured%20Output) | TypedDict, Pydantic and JSON Schema with <code>with_structured_output</code> |
| `04` | [**Output Parsers**](4_Output%20Parsers) | String, JSON, structured and Pydantic parsers |
| `05` | [**Chains**](5_Chains%20in%20Langchain) | Simple, sequential, parallel and conditional chains |
| `06` | [**Runnables**](6_Runnable%20in%20LangChain) | Sequence, parallel, passthrough, lambda and branch |
| `07` | [**Text Splitters**](7_Text%20Splitters) | Length, text structure, Markdown, Python code and semantic splitting |
| `08` | [**Vector Stores**](8_Vector%20Stores) | Chroma: add, search, filter by metadata, update |
| `09` | [**Retrievers**](9_Retrievers%20in%20Langchain) | Wikipedia, vector store, MMR, multi-query, contextual compression |
| `10` | [**YouTube RAG Bot**](10_Youtube%20Chatbot%20using%20Langchain) | Ask questions about a video using its transcript |
| `11` | [**Tool Calling**](11_Tool%20Calling%20in%20Langchain) | Custom tools and a currency converter with a local Ollama model |
| `12` | [**AI Agent**](12_AI%20Agent) | ReAct agent with web search and live weather |

## 🎬 YouTube RAG Chatbot

<img src="assets/rag.svg" alt="RAG pipeline diagram" width="100%">

The notebook fetches a video's English transcript, indexes it in FAISS, and answers questions **only from the retrieved context**.

## 🚀 Quick Start

```bash
git clone https://github.com/itskunalkumar/Gen_AI_Langchain.git
cd Gen_AI_Langchain

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
# extra packages used by some modules
pip install jupyter streamlit langchain-classic langchain-chroma chromadb faiss-cpu \
            sentence-transformers torch youtube-transcript-api ddgs wikipedia \
            pypdf langsmith requests "pydantic[email]"
```

<details>
<summary><b>🔑 API keys (.env file)</b></summary>
<br>

Add only the keys for the modules you want to run. Never commit this file.

```env
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GOOGLE_API_KEY=
GROQ_API_KEY=
HUGGINGFACEHUB_API_TOKEN=
WEATHER_API_KEY=
```

</details>

<details>
<summary><b>🦙 Local model for modules 11 and 12</b></summary>
<br>

Install [Ollama](https://ollama.com), then run:

```bash
ollama pull qwen2.5:3b
```

</details>

### ▶️ Run an example

```bash
cd "5_Chains in Langchain"
python simple_chain.py
```

```bash
cd "2_Prompts in Langchain"
streamlit run prompt_ui.py
```

For notebooks, run `jupyter notebook` and open any `.ipynb` file.

---

## 🙋 About Me

Hi, I'm **Kunal Kumar**, a Mechanical Engineering graduate (B.E., Bihar Engineering University) who enjoys turning data into useful answers. I've interned in data analytics at **Amdox Technologies** and the **Edunet Foundation**, and I was a **Smart India Hackathon 2023 finalist**.

This repository is my hands-on journey through Generative AI with LangChain, with one concept per module, building up to RAG, tool calling and agents.

- 🐍 **Python:** Pandas, NumPy, Scikit-learn, XGBoost
- 📊 **Analytics:** SQL, Power BI, DAX
- 🗄️ **Databases:** MySQL, PostgreSQL, MS SQL Server
- 🎓 **Certification:** Google Cloud Data Analytics
- 🎯 **Open to:** data analytics and mechanical / BIM engineering roles

---

<div align="center">

### 🤝 Let's Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/kunalbtech2024/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/itskunalkumar)

⭐ **If this helped you learn LangChain, give the repo a star.**

</div>
