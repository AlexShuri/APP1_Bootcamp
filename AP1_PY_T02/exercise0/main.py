from class_file.examiners import Examiner
from class_file.students import Student
from class_file.questions import Question
from logic import logic


def read_file_questions():
    result = list()
    with open('file_txt/questions.txt', 'r') as file:
        for line in file:
            result.append(Question(line))
    return result

def read_file_examiners():
    result = list()
    with open('file_txt/examiners.txt', 'r') as file:
        for line in file:
            name, gender = line.split()
            result.append(Examiner(name, gender))
    return result

def read_file_students():
    result = list()
    with open('file_txt/students.txt', 'r') as file:
        for line in file:
            name, gender = line.split()
            result.append(Student(name, gender))
    return result

def main():
    questions = read_file_questions()
    examiners = read_file_examiners()
    students = read_file_students()
    logic(students, examiners, questions)
    
if __name__ == '__main__':
    main()