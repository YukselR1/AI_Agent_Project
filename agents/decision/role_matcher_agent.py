from agents.base_agent import BaseAgent


class RoleMatcherAgent(
    BaseAgent
):

    def run(self, state):

        for task in state["tasks"]:

            task_text = task[
                "task"
            ].lower()

            preferred_roles = []

            role_keywords = {

                "DevOps Engineer": [

                    "aws",
                    "ec2",
                    "ci/cd",
                    "terraform",
                    "kubernetes",
                    "pipeline"
                ],

                "Security Specialist": [

                    "penetration",
                    "security",
                    "kvkk",
                    "sızma",
                    "network"
                ],

                "Frontend Developer": [

                    "react",
                    "ui",
                    "frontend",
                    "render",
                    "redux"
                ],

                "Backend Developer": [

                    "backend",
                    "redis",
                    "websocket",
                    "api"
                ],

                "AI Engineer": [

                    "emotion",
                    "llm",
                    "model",
                    "langchain",
                    "ai"
                ],

                "Product Manager": [

                    "feedback",
                    "feature",
                    "roadmap",
                    "customer"
                ]
            }

            for role, keywords in (

                role_keywords.items()
            ):

                if any(

                    keyword in task_text

                    for keyword in keywords
                ):

                    preferred_roles.append(
                        role
                    )

            task["preferred_roles"] = (
                preferred_roles
            )

        return state