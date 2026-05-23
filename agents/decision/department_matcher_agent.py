from agents.base_agent import BaseAgent


class DepartmentMatcherAgent(BaseAgent):

    def run(self, state):

        for task in state["tasks"]:

            task_text = task["task"].lower()

            detected_department = None

            infrastructure_keywords = [

                "aws",
                "ec2",
                "kubernetes",
                "terraform",
                "ci/cd",
                "penetration",
                "security",
                "network"
            ]

            product_keywords = [

                "customer",
                "feedback",
                "roadmap",
                "feature",
                "user research"
            ]

            engineering_keywords = [

                "react",
                "frontend",
                "backend",
                "redis",
                "websocket",
                "api",
                "optimization",
                "ui",
                "render"
            ]

            data_keywords = [

                "llm",
                "ai",
                "model",
                "deep learning",
                "emotion analysis",
                "langchain"
            ]

            if any(
                keyword in task_text
                for keyword in infrastructure_keywords
            ):

                detected_department = (
                    "Infrastructure"
                )

            elif any(
                keyword in task_text
                for keyword in product_keywords
            ):

                detected_department = (
                    "Product"
                )

            elif any(
                keyword in task_text
                for keyword in engineering_keywords
            ):

                detected_department = (
                    "Engineering"
                )

            elif any(
                keyword in task_text
                for keyword in data_keywords
            ):

                detected_department = (
                    "Data & AI"
                )

            else:

                detected_department = (
                    "Unknown"
                )

            task["detected_department"] = (
                detected_department
            )

        return state