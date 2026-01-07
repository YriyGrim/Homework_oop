class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = ['Введение в программирование']
        self.courses_in_progress = []
        self.grades = {}
    
    def rate_lecture(self, lecture, course, grade):
        if isinstance(lecture, Lecturer) and course in self.courses_in_progress and course in lecture.courses_attached and grade in range(1, 11):
            if course in lecture.grades:
                lecture.grades[course] += [grade]
            else:
                lecture.grades[course] = [grade]
        else:
            return 'Ошибка'
    
    def avg_grade(self):
        if not self.grades:
            return 0
        else:
            total = sum(sum(grades) for grades in self.grades.values())
            count = sum(len(grades) for grades in self.grades.values())
            return total / count
            
    def __str__(self):
        return f'Имя: {self.name} \n' \
        f'Фамилия: {self.surname} \n' \
        f'Средняя оценка за домашние задания: {self.avg_grade():.1f} \n' \
        f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)} \n' \
        f'Завершенные курсы: {", ".join(self.finished_courses)}'
    
    def __eq__(self, other):
        if self.avg_grade() == other.avg_grade():
            return f'Средние баллы студентов равны.'
        else:
            return f'Средние баллы студентов не равны.'
        
    def __gt__(self, other):
        if self.avg_grade() > other.avg_grade():
            return f'Студент(ка) {self.name} {self.surname} имеет больший средний балл: {self.avg_grade()}'
        else:
            return f'Студент(ка) {other.name} {other.surname} имеет больший средний балл: {other.avg_grade()}'

    def __lt__(self, other):
        if self.avg_grade() < other.avg_grade():
            return f'Студент(ка) {self.name} {self.surname} имеет меньший средний балл: {self.avg_grade()}'
        else:
            return f'Студент(ка) {other.name} {other.surname} имеет меньший средний балл: {other.avg_grade()}'


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def avg_grade(self):
        if not self.grades:
            return 0
        else:
            total = sum(sum(grades) for grades in self.grades.values())
            count = sum(len(grades) for grades in self.grades.values())
            return total / count

    def __str__(self):
        return f'Имя: {self.name} \n' \
        f'Фамилия: {self.surname} \n' \
        f'Средняя оценка за лекции: {self.avg_grade():.1f}'
    
    def __eq__(self, other):
        if self.avg_grade() == other.avg_grade():
            return f'Средние оценки преподавателей равны.'
        else:
            return f'Средние оценки преподавателей не равны.'
        
    def __gt__(self, other):
        if self.avg_grade() > other.avg_grade():
            return f'Преподаватель {self.name} {self.surname} имеет большую среднюю оценку: {self.avg_grade()}'
        else:
            return f'Преподаватель {other.name} {other.surname} имеет большую среднюю оценку: {other.avg_grade()}' 

    def __lt__(self, other):
        if self.avg_grade() < other.avg_grade():
            return f'Преподаватель {self.name} {self.surname} имеет меньшую среднюю оценку: {self.avg_grade()}'
        else:
            return f'Преподаватель {other.name} {other.surname} имеет меньшую среднюю оценку: {other.avg_grade()}'
        

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress and grade in range(1, 11):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def __str__(self):
        return f'Имя: {self.name} \n' \
        f'Фамилия: {self.surname}'
        

def course_avg(student_list, course):
    total = 0
    count = 0
    students_count = 0
    for student in student_list:
        if isinstance(student, Student) and course in student.courses_in_progress:
            students_count += 1
            grades = student.grades.get(course, [])
            total += sum(grades)
            count += len(grades)
    if students_count == 0:
        return  ValueError('На курсе ещё нет студентов')
    if count == 0:
        return  ValueError('Оценки за курсы отсутствуют')
    else:
        avg = total / count
        return f'Средняя оценка по курсу {course}: {avg:.1f}'

def lecture_avg(lecturer_list, course):
    total = 0
    count = 0
    lecturers_count = 0
    for lecturer in lecturer_list:
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached:
            lecturers_count += 1
            grades = lecturer.grades.get(course, [])
            total += sum(grades)
            count += len(grades)
    if lecturers_count == 0:
        return  ValueError('Курс еще никто не преподает')
    if count == 0:
        return  ValueError('Оценки за лекции отсутствуют')
    else:
        avg = total / count
        return f'Средняя оценка за лекции по курсу {course}: {avg:.1f}'


lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Никита', 'Онегин')
lecturers = [lecturer_1, lecturer_2]

reviewer = Reviewer('Пётр', 'Петров')

student_1 = Student('Алёхина', 'Ольга', 'Ж')
student_2 = Student('Попов', 'Евгений', 'М')
students = [student_1, student_2]
 
student_1.courses_in_progress += ['Python', 'Java', 'C++', 'Rust']
student_2.courses_in_progress += ['Python', 'C++', 'Rust']

student_2.finished_courses += ['Java']

lecturer_1.courses_attached += ['C++', 'Rust']
lecturer_2.courses_attached += ['Python', 'Java', 'Rust']
lecturer_list = [student_1, student_2]

reviewer.courses_attached += ['Python', 'C++', 'Java']

student_1.rate_lecture(lecturer_1, 'C++', 7)   
student_1.rate_lecture(lecturer_2, 'Java', 8)     
student_2.rate_lecture(lecturer_1, 'C++', 8)  
student_2.rate_lecture(lecturer_2, 'Python', 6) 

reviewer.rate_hw(student_1, 'C++', 9)
reviewer.rate_hw(student_1, 'Java', 6)
reviewer.rate_hw(student_1, 'Python', 6)
reviewer.rate_hw(student_2, 'C++', 7)
reviewer.rate_hw(student_2, 'Python', 3)


print(lecturer_1)
print(lecturer_2)

print(reviewer)

print(student_1)
print(student_2)

print(student_2 == student_1)
print(student_2 > student_1)
print(student_2 < student_1)

print(lecturer_2 == lecturer_1)
print(lecturer_2 > lecturer_1)
print(lecturer_2 < lecturer_1)

print(course_avg(students, 'Python'))
print(course_avg(students, 'Java'))
print(course_avg(students, 'C++'))
print(course_avg(students, 'Go'))
print(course_avg(students, 'Rust'))

print(lecture_avg(lecturers, 'Python'))
print(lecture_avg(lecturers, 'Java'))
print(lecture_avg(lecturers, 'C++'))
print(lecture_avg(lecturers, 'Go'))
print(lecture_avg(lecturers, 'Rust'))