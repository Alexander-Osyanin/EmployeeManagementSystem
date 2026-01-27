import unittest # Импорт модуля для создания авто-тестов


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


# unittest автоматически найдет все методы test_* и выполнит их
class TestEmployeeHierarchy(unittest.TestCase):
    def test_employee(self):
        emp = Employee("Иван", 50000)
        self.assertEqual(emp.calculate_pay(), 50000)
        # Если фактические данные не совпадут с ожидаемыми, то тест провалится
        # assertEqual - это метод проверки в unittest, который сравнивает два значения

    def test_manager(self):
        mgr = Manager("Петр", 60000, 15000)
        self.assertEqual(mgr.calculate_pay(), 75000)

    def test_developer(self):
        dev = Developer("Анна", 75000, "Python")
        self.assertEqual(dev.get_details(), "Разработчик: Анна, язык: Python")


if __name__ == '__main__':
    unittest.main()