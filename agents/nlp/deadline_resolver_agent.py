from agents.base_agent import BaseAgent
from langchain_ollama import ChatOllama


class DeadlineResolverAgent(BaseAgent):

    def __init__(self):

        self.llm = ChatOllama(
            model="gemma3:4b",
            temperature=0
        )

    def run(self, state):

        tasks = state.get(
            "tasks",
            []
        )

        resolved_tasks = []

        for task in tasks:

            # -------------------------------------------------
            # DECISION TASKLARIN DEADLINE'I OLMAZ
            # -------------------------------------------------

            if (
                task.get(
                    "intent",
                    ""
                ).upper()
                ==
                "DECISION"
            ):

                task["deadline"] = (
                    "Belirtilmemiş"
                )

                resolved_tasks.append(task)

                continue

            task_text = task.get(
                "task",
                ""
            )

            # -------------------------------------------------
            # SADECE TASK'IN GEÇTİĞİ CONTEXT
            # -------------------------------------------------

            context_chunk = task.get(
                "context_chunk",
                ""
            )

            prompt = f"""
Sen bir zaman çözümleyicisisin.

Aşağıdaki görev için,
SADECE görevin geçtiği konuşma parçasındaki
deadline veya zaman bilgisini bul.

KURALLAR:

1.
Başka görevlerin tarihlerini ASLA dahil etme.

2.
Sadece bu görevle doğrudan ilişkili zamanı çıkar.

3.
Birden fazla deadline görürsen,
yalnızca bu göreve ait olanı seç.

4.
Eğer net bir deadline yoksa:
BELIRTILMEDI
yaz.

5.
Açıklama yapma.

6.
Tek satır cevap ver.

GÖREV:
{task_text}

GÖREVİN GEÇTİĞİ KONUŞMA PARÇASI:
{context_chunk}
"""

            try:

                response = (
                    self.llm
                    .invoke(prompt)
                    .content
                    .strip()
                )

                # -------------------------------------------------
                # RESPONSE CLEANING
                # -------------------------------------------------

                response = " ".join(
                    response.splitlines()
                ).strip()

                if (
                    not response
                    or
                    "belirtilmedi"
                    in response.lower()
                    or
                    len(response) > 60
                ):

                    task["deadline"] = (
                        "Belirtilmemiş"
                    )

                else:

                    task["deadline"] = (
                        response
                    )

            except Exception:

                task["deadline"] = (
                    "Belirtilmemiş"
                )

            resolved_tasks.append(
                task
            )

        state["tasks"] = resolved_tasks

        return state