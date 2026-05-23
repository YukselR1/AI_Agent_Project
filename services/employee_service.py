import json

from services.employee_normalizer_service import (
    EmployeeNormalizerService
)


class EmployeeService:

    def __init__(self):

        self.normalizer = (
            EmployeeNormalizerService()
        )

    def load_employees(self):

        with open(
            "data/employees.json",
            "r",
            encoding="utf-8"
        ) as file:

            employees = json.load(file)

        normalized_employees = (
            self.normalizer.normalize(
                employees
            )
        )

        return normalized_employees