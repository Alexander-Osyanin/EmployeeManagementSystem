class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary  # Защищенный атрибут (инкапсуляция)

    def calculate_pay(self):
        """Возвращает базовую зарплату."""
        return self._salary

    def get_details(self):
        """Возвращает строку с именем и должностью."""
        return f"Сотрудник: {self.name}, должность: Не указана"


class Manager(Employee):
    def __init__(self, name, salary, bonus=10000):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_pay(self):
        """Переопределяет: добавляет фиксированный бонус (полиморфизм)."""
        return super().calculate_pay() + self.bonus


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def get_details(self):
        """Переопределяет: включает язык программирования (полиморфизм)."""
        return f"Разработчик: {self.name}, язык: {self.language}"


# Логика: список сотрудников и полиморфный цикл
if __name__ == "__main__":
    employees = [
        Employee("Иван Иванов", 50000),
        Manager("Петр Петров", 60000, 15000),
        Developer("Анна Сидорова", 75000, "Python"),
        Manager("Мария Кузнецова", 65000),
        Developer("Александр Осянин", 70000, "JavaScript")
    ]

    print("Итоговая зарплата и данные сотрудников:")
    for emp in employees:
        print(f"{emp.get_details()} — Зарплата: {emp.calculate_pay()} руб.")
