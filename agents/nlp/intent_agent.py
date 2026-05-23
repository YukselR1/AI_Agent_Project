from agents.base_agent import BaseAgent


class IntentAgent(BaseAgent):

    def run(self, state):

        for task in state["tasks"]:

            if task.get("intent"):

                continue

            task_text = task.get(
                "task",
                ""
            ).lower()

            detected_intent = "TASK"

            if any(

                keyword in task_text

                for keyword in [

                    "risk",
                    "gecikme",
                    "yavaşlama",
                    "problem",
                    "kritik"
                ]
            ):

                detected_intent = "RISK"

            elif any(

                keyword in task_text

                for keyword in [

                    "zorunlu",
                    "manuel onay",
                    "bundan sonra",
                    "kesinlikle"
                ]
            ):

                detected_intent = "DECISION"

            task["intent"] = (
                detected_intent
            )

        return state