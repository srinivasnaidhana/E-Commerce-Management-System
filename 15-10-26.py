class Person:
    def __init__(self,person_id,name,age,email):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.email = email
    def validate_age(self):
        return self.age > 0
    def display_person(self):
            print(f'person_id:{self.person_id}')
            print(f'name:{self.name}')
            print(f'age:{self.age}')
            print(f'email:{self.email}')
class Student(Person):
    def __init__(self,person_id,name,age,email,course,marks,attendance):
        super().__init__(person_id,name,age,email)
        self.course = course
        self.marks = marks
        self.attendance = attendance
        if marks <0 and marks>100:
            print("Marks must be between 0 and 100")
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100")
    def calculate_grade(self):
        if self.marks >= 90:
            return "A Grade"
        elif self.marks >= 75:
            return "B Grade"
        elif self.marks >= 60:
            return "C Grade"
        elif self.marks >= 40:
            return "D Grade"
        else:
            return "Fail"     
    def display_student(self):
        print("---------- Student Details ----------")
        self.display_person()
        print(f"Course: {self.course}")
        print(f"Marks: {self.marks}")
        print(f"Attendance: {self.attendance}%")
        print(f"Grade: {self.calculate_grade()}")
        grade = self.calculate_grade()
class faculty(Person):
    def __init__(self, person_id, name, age, email,department,salary,experience_years):
        super().__init__(person_id, name, age, email)
        self.department = department
        self.salary = salary
        self.experience_years = experience_years
    def calculate_bonus(self):
        if self.experience_years >= 10:
            bonus_percentage= 20 
        elif self.experience_years >= 5:
            bonus_percentage = 10
        else:
            bonus_percentage = 5
        bonus = self.salary * (bonus_percentage / 100)
        return bonus
    def display_faculty(self):
        print("-----------Faculty Details-------------")
        self.display_person()
        print(f"ID: {self.person_id}")
        print(f"Name: {self.name}")
        print(f'department:{self.department}')
        print(f"Monthly Salary: ₹{self.salary}")
        print(f'experience_years:{self.experience_years}')
        print(f"Bonus: ₹{self.calculate_bonus():.0f}")
        bonus = self.calculate_bonus
class Staff(Person):
    def __init__(self, person_id, name, age, email,designation,working_hours,overtime_hours):
        super().__init__(person_id, name, age, email)
        self.designation = designation
        self.working_hours = working_hours
        self.overtime_hours = overtime_hours
    def calculate_overtime_pay(self):
        overtime_pay = self.overtime_hours * 200
        return overtime_pay
    def display_staff(self):
        print("---------------Staff Details-----------")
        print(f'ID:{self.person_id}')
        print(f'Name:{self.name}')
        print(f'designation:{self.designation}')
        print(f'working_hours:{self.working_hours}')
        print(f'overtime_hours:{self.overtime_hours}')
        overtime_pay = self.calculate_overtime_pay()
        print(" overtime_pay:", overtime_pay)
student1 = Student(    101, "Rahul", 20, "rahul@example.com",    "Python", 85, 92)
faculty1 = faculty(    201, "Priya", 35, "priya@example.com",    "Computer Science", 60000, 8)
staff1 = Staff(    301, "Amit", 28, "amit@example.com",    "Lab Assistant", 8, 2)
student1.display_student()
print()
faculty1.display_faculty()
print()
staff1.display_staff()