# LLM Engineering Projects

My early LLM projects, from when I started building with large language models: prompting, tool calling, retrieval and simple UIs. Each folder is self-contained.

For my more recent, tested and evaluated work, see [AI Operations Agent](https://github.com/moatazsaad/ai-operations-automation-agent) (agents + MCP, live demo) and [Legal AI Assistant](https://github.com/moatazsaad/legal-ai-assistant) (RAG with measured retrieval).

| Project | What it does | Stack |
|---|---|---|
| [HR RAG System](./HR%20RAG%20System/) | Ask questions about employee records in plain English. RAG over the public IBM HR Attrition sample (1,470 fictional employees), with a FastAPI endpoint and a Gradio UI | LangChain · Chroma · OpenAI · FastAPI |
| [AI Powered Research Assistant](./AI%20Powered%20Research%20Assistant/) | Extracts and summarizes key points from web pages and PDFs, with a credibility check | OpenAI · BeautifulSoup · PyMuPDF |
| [FlightAI Assistant](./FlightAI%20Assistant/) | Airline customer-support chatbot with function calling, generated images (DALL·E 3) and spoken replies (TTS) | OpenAI · Gradio |
| [GPT Web Summarizer](./GPT%20Web%20Summarizer/) | Summarizes any web page in several formats | OpenAI |

The HR RAG System used to be a separate repo (`hr-rag-system`) and was moved here.

All projects need an `OPENAI_API_KEY` in a `.env` file (never committed).
