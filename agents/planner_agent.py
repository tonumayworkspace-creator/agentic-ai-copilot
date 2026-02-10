from config import USE_OPENAI


class PlannerAgent:
    def __init__(self):
        self.use_openai = USE_OPENAI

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
                # Hard fallback if OpenAI cannot even initialize
                self.use_openai = False

    def plan(self, user_goal: str) -> str:
        # ✅ LOCAL FALLBACK (always safe)
        if not self.use_openai:
            return (
                "1. Understand the goal\n"
                "2. Identify required computation\n"
                "3. Write Python logic\n"
                "4. Execute and return result"
            )

        # ✅ OPENAI PATH (safe-wrapped)
        try:
            messages = [
                self.SystemMessage(
                    content=(
                        "You are a planning agent. "
                        "Break the user goal into clear, numbered steps. "
                        "Do NOT execute."
                    )
                ),
                self.HumanMessage(content=user_goal)
            ]

            response = self.llm.invoke(messages)
            return response.content

        except Exception:
            # Any runtime OpenAI failure → fallback
            return (
                "1. Understand the goal\n"
                "2. Identify required computation\n"
                "3. Write Python logic\n"
                "4. Execute and return result"
            )
