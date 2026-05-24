from agents.base_agent import BaseAgent

from services.employee_service import (
    EmployeeService
)

from services.embedding_service import (
    EmbeddingService
)


class MatchingAgent(BaseAgent):

    def __init__(self):

        self.employee_service = (
            EmployeeService()
        )

        self.embedding_service = (
            EmbeddingService()
        )

    def build_employee_profile_text(
        self,
        employee
    ):

        role = employee.get(
            "role",
            ""
        )

        department = employee.get(
            "department",
            ""
        )

        skills = employee.get(
            "skills",
            []
        )

        if not isinstance(skills, list):
            skills = [str(skills)]

        skills_text = " ".join(skills)

        profile_text = f"""

        Role:
        {role}

        Department:
        {department}

        Skills:
        {skills_text}

        """

        return profile_text.strip()

    def run(self, state):

        employees = (
            self.employee_service
            .load_employees()
        )

        matched_tasks = []

        for task in state["tasks"]:

            # -------------------------
            # EXPLICIT ASSIGNMENT
            # -------------------------

            if task.get(
                "assignment_source"
            ) == "explicit":

                task["assignee"] = (
                    task.get(
                        "matched_employee",
                        "UNASSIGNED"
                    )
                )

                matched_tasks.append(task)

                continue

            task_text = task.get(
                "task",
                ""
            )

            detected_department = task.get(
                "detected_department",
                "Unknown"
            )

            preferred_roles = task.get(
                "preferred_roles",
                []
            )

            # -------------------------
            # TASK EMBEDDING
            # -------------------------

            task_embedding = (
                self.embedding_service
                .create_embedding(
                    task_text
                )
            )

            best_employee = None
            best_score = -999

            # -------------------------
            # EMPLOYEE MATCHING
            # -------------------------

            for employee in employees:

                employee_department = (
                    employee.get(
                        "department",
                        ""
                    )
                )

                employee_role = (
                    employee.get(
                        "role",
                        ""
                    )
                )

                profile_text = (
                    self
                    .build_employee_profile_text(
                        employee
                    )
                )

                profile_embedding = (
                    self.embedding_service
                    .create_embedding(
                        profile_text
                    )
                )

                similarity_score = (
                    self.embedding_service
                    .similarity(
                        task_embedding,
                        profile_embedding
                    )
                )

                # -------------------------
                # DEPARTMENT BOOST
                # -------------------------

                if (
                    detected_department
                    != "Unknown"
                ):

                    if (
                        employee_department
                        ==
                        detected_department
                    ):

                        similarity_score += 0.20

                # -------------------------
                # ROLE BOOST
                # -------------------------

                if preferred_roles:

                    for preferred_role in preferred_roles:

                        if (
                            preferred_role
                            .lower()
                            in
                            employee_role.lower()
                        ):

                            similarity_score += 0.25
                            break

                # -------------------------
                # WORKLOAD PENALTY
                # -------------------------

                active_tasks = (
                    employee.get(
                        "active_tasks",
                        0
                    )
                )

                similarity_score -= (
                    active_tasks * 0.03
                )

                # -------------------------
                # SUCCESS BONUS
                # -------------------------

                success_rate = (
                    employee.get(
                        "success_rate",
                        0
                    )
                )

                similarity_score += (
                    success_rate * 0.05
                )

                # -------------------------
                # BEST MATCH
                # -------------------------

                if similarity_score > best_score:

                    best_score = (
                        similarity_score
                    )

                    best_employee = employee

            # -------------------------
            # FINAL ASSIGNMENT
            # -------------------------

            if best_employee:

                matched_employee = (
                    best_employee.get(
                        "name",
                        "NO_MATCH"
                    )
                )

                task[
                    "matched_employee"
                ] = matched_employee

                task[
                    "assignee"
                ] = matched_employee

                task[
                    "matching_score"
                ] = round(
                    float(best_score),
                    3
                )

            else:

                task[
                    "matched_employee"
                ] = "NO_MATCH"

                task[
                    "assignee"
                ] = "UNASSIGNED"

                task[
                    "matching_score"
                ] = 0.0

            matched_tasks.append(task)

        state["tasks"] = matched_tasks

        return state