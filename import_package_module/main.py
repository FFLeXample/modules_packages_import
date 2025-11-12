import datetime
from application.salary import calculate_salary
from application.db.people import get_employes

if __name__ == '__main__':
    calculate_salary()
    employees = get_employes()
    print("Список сотрудников:", employees)