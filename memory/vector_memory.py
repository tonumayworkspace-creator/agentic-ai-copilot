from config import USE_OPENAI


class VectorMemory:
    """
    Vector memory with safe runtime toggle.
    - If USE_OPENAI = true  -> FAISS + OpenAI embeddings
    - If USE_OPENAI = false -> no-op memory (safe)
    """

    def __init__(self):
        self.use_openai = USE_OPENAI
        self.vectorstore = None

        if self.use_openai:
            try:
                from pathlib import Path
                from langchain_openai import OpenAIEmbeddings
                from langchain_community.vectorstores import FAISS

                self.Path = Path
                self.FAISS = FAISS
                self.embeddings = OpenAIEmbeddings()

                self.vector_dir = Path("memory/faiss_index")

                if self.vector_dir.exists():
                    self.vectorstore = FAISS.load_local(
                        self.vector_dir,
                        self.embeddings,
                        allow_dangerous_deserialization=True
                    )
                else:
                    self.vectorstore = FAISS.from_texts(
                        texts=["Initial memory"],
                        embedding=self.embeddings
                    )
                    self.vectorstore.save_local(self.vector_dir)

            except Exception:
                # Hard fallback if anything fails
                self.use_openai = False
                self.vectorstore = None

    def add_run(self, run_data: dict):
        if not self.use_openai or self.vectorstore is None:
            return  # safe no-op

        try:
            import json
            text = json.dumps(run_data)
            self.vectorstore.add_texts([text])
            self.vectorstore.save_local(self.vector_dir)
        except Exception:
            pass

    def search(self, query: str, k: int = 3):
        if not self.use_openai or self.vectorstore is None:
            return []

        try:
            docs = self.vectorstore.similarity_search(query, k=k)
            return [doc.page_content for doc in docs]
        except Exception:
            return []
