# class definition
class Student():
    def __init__(self):
        self.name = ""
        self.age = 0
        self.atrybut = []

def main():
    # object creation based on the class
    student1 = Student()
    student2 = Student()
    student1.name = "Dominic"
    student1.age = 19
    student2.name = "Olivia"
    student2.age = 21

    student3 = Student()
    student3.name = "Jan"
    student3.age = 20
    student3.atrybut = [1,2,3]
    student1.atrybut = [1,9]
    student2.atrybut = [2,1]

    print('LIST OF STUDENTS')
    print('================')
    print(f'{student1.name}, {student1.age} years old, tablica: {student1.atrybut}')
    print(f'{student2.name}, {student2.age} years old, tablica: {student2.atrybut}')
    print(f'{student3.name}, {student3.age} years old, tablica: {student3.atrybut}')

if __name__ == "__main__":
    main()