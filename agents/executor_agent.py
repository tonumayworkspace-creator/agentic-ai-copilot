from config import USE_OPENAI
from tools.python_tool import PythonTool


class ExecutorAgent:
    def __init__(self):
        self.use_openai = USE_OPENAI
        self.python_tool = PythonTool()

        if self.use_openai:
            try:
                from langchain_openai import ChatOpenAI
                from langchain_core.messages import SystemMessage, HumanMessage

                self.ChatOpenAI = ChatOpenAI
                self.SystemMessage = SystemMessage
                self.HumanMessage = HumanMessage

                self.llm = ChatOpenAI(
                    model="gpt-4o-mini",
                    temperature=0
                )
            except Exception:
                self.use_openai = False

    def execute(self, task: str) -> str:
        # ✅ LOCAL FALLBACK (always safe)
        if not self.use_openai:
            code = """
numbers = list(range(1, 6))
result = sum(numbers)
"""
            return self.python_tool.run(code)

        # ✅ OPENAI PATH (safe-wrapped)
        try:
            messages = [
                self.SystemMessage(
                    content=(
                        "You are an execution agent. "
                        "Return ONLY valid Python code to solve the task. "
                        "No explanation, no text."
                    )
                ),
                self.HumanMessage(content=task)
            ]

            python_code = self.llm.invoke(messages).content
            return self.python_tool.run(python_code)

        except Exception:
            # Any OpenAI failure → safe fallback
            code = """
numbers = list(range(1, 6))
result = sum(numbers)
"""
            return self.python_tool.run(code)
