from core.search import DuckDuckGoSearch
from core.fetcher import WebFetcher
from core.model import OllamaClient

class ReActWebAgent:
    def __init__(self):
        self.search = DuckDuckGoSearch()
        self.fetcher = WebFetcher()
        self.llm = OllamaClient()

    def answer_stream(self, question):
        # Step 1: user question
        yield {"type": "thinking", "message": "AI thinking..."}
        yield {"type": "user", "message": f"User asks: {question}"}

        # Step 2: search web
        yield {"type": "action", "message": f"Let me search the web for '{question}'"}
        search_results = self.search.search(question)

        # Step 3: fetch snippets
        snippets = []
        for s in search_results[:4]:
            txt = self.fetcher.fetch_page_text(s["href"])
            if len(txt) > 50:
                snippet = f"{s['title']}: {txt[:400]}"
                snippets.append(snippet)
                yield {"type": "observation", "message": f"Web says: {snippet}"}

        # Step 4: LLM final answer
        context = "\n\n".join(snippets)
        prompt = f"""You are a helpful AI that answers based on web context.

Question: {question}

Context:
{context}

Answer with facts and cite sources [1], [2], etc.
"""
        answer = self.llm.generate(prompt)
        yield {"type": "answer", "message": f"The answer is: {answer}"}

        # Step 5: return final sources
        yield {"type": "sources", "sources": search_results[:4]}
