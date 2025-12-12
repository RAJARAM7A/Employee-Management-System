class Employee:
    def __init__(self,name,emp_id,base_salary):
        self.name=name
        self.emp_id=emp_id
        self.base_salary=base_salary
    def calculate_salary(self):
        return self.base_salary
    def display_info(self):
        print(f"Name:{self.name},ID:{self.emp_id}, Salary:{self.calculate_salary()}",)
class Permanent_Employee (Employee):
    def __init__(self,name,emp_id,base_salary, bonus):
            super().__init__(name,emp_id,base_salary)
            self.bonus=bonus
    def calculate_salary(self):
            return self.base_salary + self.bonus
class Contracted_Employee (Employee):
    def __init__(self,name,emp_id,base_salary, contract_allowance):
        super().__init__(name,emp_id,base_salary)
        self.contract_allowance=contract_allowance
    def calculate_salary(self):
        return self.base_salary + self.contract_allowance
class Manager(Employee):
    def __init__(self,name,emp_id,base_salary, incentive):
        super().__init__(name,emp_id,base_salary)
        self.incentive=incentive
    def calculate_salary(self):
        return self.base_salary + self.incentive
class Department:
    def __init__(self,dept_name):
        self.dept_name=dept_name
        self.employees=[]
    def add_employee(self,employee):
        self.employees.append(employee)
    def display_department_info(self):
        print(f"department:{self.dept_name}")
        for emp in self.employees:
            emp.display_info()
if __name__=="__main__":
    emp1 = Permanent_Employee("Packiya Raj",101,3000,50)
    emp2 = Contracted_Employee("Rahul",102,3000,50)
    emp3 = Manager("Rajaram",103,700000,10000)
dept = Department("EEE Department")
dept.add_employee(emp1)
dept.add_employee(emp2)
dept.add_employee(emp3)
dept.display_department_info()