from agents.base_agent import BaseAgent
from services.employee_service import EmployeeService

class ExplicitAssignmentAgent(BaseAgent):
    def __init__(self):
        self.employee_service = EmployeeService()

    def run(self, state):
        employees = self.employee_service.load_employees()

        for task in state["tasks"]:
            # 1. LLM'den gelen ismi temizle ve küçük harfe çevir
            raw_assignee = str(task.get("assignee", "UNASSIGNED")).strip().lower()
            
            explicit_found = False

            if raw_assignee not in ["unassigned", "none", ""]:
                for employee in employees:
                    # 2. Veritabanındaki orijinal isim
                    original_name = employee.get("name", "")
                    
                    if not original_name:
                        continue
                        
                    # 3. Veritabanındaki ismi küçük harfe çevir ve sadece ilk adını al
                    full_name_lower = original_name.lower()
                    first_name = full_name_lower.split()[0]

                    # 4. ESNEK EŞLEŞTİRME (Sağlamlık burada başlıyor)
                    # LLM sadece "zeynep" dediyse (first_name) veya "zeynep kaya" dediyse yakala
                    if raw_assignee in full_name_lower or first_name in raw_assignee:
                        
                        # Eşleşme bulundu! Veritabanındaki düzgün formatlı ("Zeynep Kaya") ismi kaydet.
                        task["assignee"] = original_name
                        task["matched_employee"] = original_name
                        task["assignment_source"] = "explicit"
                        explicit_found = True
                        break # Eşleştiği için diğer personellere bakmayı bırak

            # 5. Hiçbir eşleşme bulunamadıysa (Fallback)
            if not explicit_found:
                task["assignee"] = "UNASSIGNED"
                task["assignment_source"] = "auto"

        return state