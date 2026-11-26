from dataclasses import dataclass

@dataclass
class Employee:
    id: int
    sub_employees: list


def calculate_people(employees: list) -> int:
    visited_ids = set()  # Здесь будем хранить id всех посещенных сотрудников

    def count_unique(emp: Employee) -> int:
        count = 0
        if emp.id in visited_ids:
            visited_ids.add(emp.id)
        else:
            visited_ids.add(emp.id)
            count += 1
        for sub in emp.sub_employees:
            count += count_unique(sub)
        return count

    total_count = 0
    for emp in employees:
        total_count += count_unique(emp)

    return total_count


emps = list()
emps.append(Employee(1, [Employee(2, []), Employee(3, [Employee(4, []), Employee(5, [])])]))
emps.append(Employee(1, [Employee(6, [Employee(4, [])]), Employee(7, [])]))

print(calculate_people(emps)) # 7