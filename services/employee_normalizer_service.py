class EmployeeNormalizerService:

    def normalize(self, employees):

        normalized = []

        for employee in employees:

            normalized_employee = {

                "id": employee["ID"],

                "name": employee["İsim"],

                "role": employee["Rol"],

                "department": employee["Departman"],

                "skills": [

                    skill.strip()

                    for skill in employee[
                        "Yetenekler (Skill Set)"
                    ].split(",")
                ],

                "active_tasks": employee[
                    "Aktif Görev"
                ],

                "last_completed_task": employee[
                    "Son Tamamlanan Görev"
                ],

                "success_rate": employee[
                    "Başarı Oranı"
                ]
            }

            normalized.append(
                normalized_employee
            )

        return normalized