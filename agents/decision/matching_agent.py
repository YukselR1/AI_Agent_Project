from agents.base_agent import BaseAgent
from services.employee_service import EmployeeService
from services.embedding_service import EmbeddingService

class MatchingAgent(BaseAgent):
    def __init__(self):
        self.employee_service = EmployeeService()
        self.embedding_service = EmbeddingService()

    def run(self, state):
        employees = self.employee_service.load_employees()
        matched_tasks = []

        for task in state["tasks"]:
            
            # -------------------------
            # 1. EXPLICIT ASSIGNMENT (KUSURSUZ KORUMA)
            # -------------------------
            if task.get("assignment_source") == "explicit":
                # Ajan daha önce ismi bulduysa, onu alıp assignee alanına sabitliyoruz!
                task["assignee"] = task.get("matched_employee", "UNASSIGNED")
                matched_tasks.append(task)
                continue

            task_text = task["task"]
            detected_department = task.get("detected_department", "Unknown")
            preferred_roles = task.get("preferred_roles", [])

            # -------------------------
            # 2. DEPARTMENT FILTERING
            # -------------------------
            candidate_employees = []
            if detected_department != "Unknown":
                for employee in employees:
                    if employee.get("department") == detected_department:
                        candidate_employees.append(employee)
            
            if not candidate_employees:
                candidate_employees = employees

            # -------------------------
            # 3. SEMANTIC MATCHING (Yapay Zeka)
            # -------------------------
            task_embedding = self.embedding_service.create_embedding(task_text)
            best_employee = None
            best_score = -1

            for employee in candidate_employees:
                # Becerileri birleştir
                skills_list = employee.get("skills", [])
                skills_text = " ".join(skills_list) if isinstance(skills_list, list) else str(skills_list)
                
                skill_embedding = self.embedding_service.create_embedding(skills_text)
                similarity_score = self.embedding_service.similarity(task_embedding, skill_embedding)

                # ROLE BOOST
                if employee.get("role") in preferred_roles:
                    similarity_score += 0.35

                # WORKLOAD PENALTY
                similarity_score -= (employee.get("active_tasks", 0) * 0.03)

                # SUCCESS BONUS
                similarity_score += (employee.get("success_rate", 0) * 0.05)

                if similarity_score > best_score:
                    best_score = similarity_score
                    best_employee = employee

            # -------------------------
            # 4. NİHAİ ATAMALARI SENKRONİZE ET
            # -------------------------
            if best_employee:
                task["matched_employee"] = best_employee.get("name", "NO_MATCH")
                task["matching_score"] = round(float(best_score), 3)
                # İŞTE SİSTEMİ KURTARAN SATIR:
                task["assignee"] = task["matched_employee"]
            else:
                task["matched_employee"] = "NO_MATCH"
                task["matching_score"] = 0.0
                task["assignee"] = "UNASSIGNED"

            matched_tasks.append(task)

        state["tasks"] = matched_tasks
        return state