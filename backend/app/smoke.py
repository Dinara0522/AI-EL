"""Manual local model check on two development questions, never the held-out set."""
import logging

from .grounded import AgentRequest, run_agent
from .knowledge import KnowledgeBase
from .local_llm import LocalLLM
from .seed import curated


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    store = KnowledgeBase()
    store.add_documents(curated())
    for lang, question in [("ru", "На каких языках отвечает 111?"),
                           ("kk", "111 қай тілдерде жауап береді?")]:
        result = run_agent(AgentRequest(question=question, language=lang), store, LocalLLM())
        print(lang, "abstained", result.abstained, "verified", result.retrieved_count,
              "citations", [c.document_id for c in result.citations])
