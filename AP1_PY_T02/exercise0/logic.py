from table import update_console, table, result
from multiprocessing import Process, Manager, Lock, Event
import time
import random

def filling_examiner_dict(examiners, examiner_dict):
    id = 1
    for obj in examiners:
        examiner_dict[id] = {
            'id' : id,
            'name' : obj.name,
            'gender' : obj.gender,
            'mood' : obj.mood,
            'lunch_time' : obj.lunch_time,
            'fail' : obj.fail,
            'work_time' : obj.work_time,
            'lunch' : obj.lunch,
            'student_id' : None,
            'current_student' : '-', 
            'count_students' : obj.count_students,
            'object' : obj
        }
        id += 1
        
def filling_student_dict(students, student_dict):
    id = 1
    for obj in students:
        student_dict[id] = {
            'id' : id,
            'name' : obj.name,
            'gender' : obj.gender,
            'status' : obj.status,
            'examiner' : obj.examiner,
            'work_time' : obj.work_time,
            'question' : obj.question,
            'object' : obj
        }
        id += 1

def filling_question_dict(questions, questions_dict):
    id = 1
    for obj in questions:
        questions_dict[id] = {
            'id' : id,
            'question' : obj,
            'correct_answer' : 0
        }
        id += 1
    
def update_dict(id, collection, new_data):
    old = collection[id]
    new = dict(old)
    for key, value in new_data.items(): 
        if key in new_data:
            new[key] = value
    collection[id] = new

def go_to_lunch(examiner_id, examiner_dict, lunch_time, lock):
    time.sleep(lunch_time)
    with lock:
        new_data = {
            'lunch' : False
        }
        update_dict(examiner_id, examiner_dict, new_data)

def check_lunch(start_time, examiner_dict, lock, stop_event):
    while not  stop_event.is_set():
        with lock:
            if time.time() - start_time >= 30:
                for keys, values in examiner_dict.items():
                    if values['current_student'] != '-' and not values['lunch']:
                        lunch_time = values['object'].generate_lunch()
                        new_data = {
                            'lunch_time' : lunch_time,
                            'lunch' : True
                        }
                        update_dict(keys, examiner_dict, new_data)
                        p = Process(target = go_to_lunch, args = (keys, examiner_dict, lunch_time, lock))
                        p.daemon = True
                        p.start()
        time.sleep(0.5)
                    
        
def grade_answer(examiner, student, questions_dict):
    count_question = 1
    good = 0
    fail = 0
    list_questions = list()
    while count_question < 4:
        exam_question = random.randint(1, len(questions_dict))
        question = questions_dict[exam_question]
        if exam_question not in list_questions:
            list_questions.append(exam_question)
            examiner_answer = examiner.generate_answer(question['question'])
            student_answer = student.answer(question['question'])
            count_question += 1 
            if student_answer in examiner_answer:
                correct_answer = question['correct_answer'] + 1
                good += 1
                new_data = {
                    'correct_answer' : correct_answer
                }
                update_dict(exam_question, questions_dict, new_data)
            else:
                fail += 1   
    return 'Cдал' if good > fail else 'Провалил'
    
        
def simulated_exam(examiner_id, student_id, student_dict, examiner_dict, questions_dict):  
    examiner = examiner_dict[examiner_id]
    student = student_dict[student_id]
    examiner_mood = examiner['object'].generate_mood()
    status = 'Идет экзамен'

    if examiner_mood == "Good":
        status = 'Cдал'
    elif examiner_mood == "Bad":
        status = 'Провалил'
    else:
        status = grade_answer(examiner['object'], student['object'], questions_dict)
    time.sleep(student['work_time'])               
    new_student = {
        'status' : status,            
        }
    update_dict(student_id, student_dict, new_student)
    work_time = examiner['work_time'] + student['work_time']
    if status == "Cдал":
        new_examiner = {
            'work_time' : work_time,
            'current_student' : '-',            
            }
    else:
        fail_student = examiner['fail'] + 1
        new_examiner = {
            'fail' : fail_student,
            'work_time' : work_time,
            'current_student' : '-'
       }
    update_dict(examiner_id, examiner_dict, new_examiner)
    

def work_students(students):
    for student in students:
        student.work_time = random.uniform(len(student.name) - 1,
                                           len(student.name) + 1)

def result_exam_time(examiner_dict):
    time = 0
    for keys, values in examiner_dict.items():
        if values['work_time'] + values['lunch_time'] > time:
            time = values['work_time'] + values['lunch_time']
    return time

def result_exam_status(student_dict):
    good_exam = 0
    for keys, values in student_dict.items():
        if values['status'] == 'Cдал':
            good_exam += 1
    result = (good_exam * 100) / len(student_dict)
    if result >= 85:
        return 'экзамен удался'
    else:
        return 'экзамен не удался'

def result_top_student(student_dict):
    result = list()
    time_student = float('inf')
    for keys, values in student_dict.items():
        if values['status'] == 'Cдал':
            if values['work_time'] < time_student:
                time_student = values['work_time']
                name = values['name']
                result.clear()
                result.append(name)
            elif values['work_time'] == time_student:
                name = values['name']
                result.append(name)
    if len(result) == 0:
        result.append("нет лучшего студента")
    return result

def result_top_examiner(examiner_dict):
    perent_good = 0
    result = list()
    for keys, values in examiner_dict.items():
        temp =  100 - ((values['fail'] * 100) / values['count_students'])
        if temp > perent_good:
            perent_good = temp
            result.clear()
            result.append(values['name'])
        elif temp == perent_good and perent_good != 0:
            result.append(values['name'])
    if len(result) == 0:
        result.append("нет лутшего экзаменатора")
    return result
    
def result_str(string):
    return ', '.join(string) if string else ""

def result_delete_student(student_dict):
    work_time = float('inf')
    name = None
    for keys, values in student_dict.items():
        if values['status'] == 'Провалил' and values['work_time'] < work_time:
            name = values['name']
            work_time = values['work_time']
    return name

def result_top_question(questions_dict):
    count_good = 0
    result = list()
    for keys, values in questions_dict.items():
        if values['correct_answer'] > count_good:
            count_good = values['correct_answer']
            question = str(values['question'])
            result.clear()
            result.append(question)
        elif values['correct_answer'] == count_good:
            question = str(values['question'])
            result.append(question)
    return result

def filling_result_dict(examiner_dict, student_dict, questions_dict):
    result_time = result_exam_time(examiner_dict)
    top_student = result_top_student(student_dict)
    top_student = result_str(top_student)
    top_examiner = result_top_examiner(examiner_dict)
    top_examiner = result_str(top_examiner)
    delete_student = result_delete_student(student_dict)
    top_question = result_top_question(questions_dict)
    top_question = result_str(top_question)
    result_exam = result_exam_status(student_dict)
    result = {
        'time' : result_time,
        'name_top_student' : top_student,
        'name_top_examiner' : top_examiner,
        'name_delete_student' : delete_student,
        'top_question' : top_question,
        'result' : result_exam
    }
    return result
    

def worker(examiner_id, student_dict, examiner_dict, questions_dict, lock, stop_event):
    while not stop_event.is_set(): 
        student = 0
        flag = False 
        with lock:
            student_list = list()
            for keys, values in student_dict.items():
                if values['status'] == 'Очередь':
                    student_list.append(keys)   
            if len(student_list) == 0:
                break
            # Первоначальная замена данных при нахождение студентов
            for student_id, values in student_dict.items():
                examiner = (values['examiner'] is None and examiner_dict[examiner_id]['current_student'] == '-' and 
                    not examiner_dict[examiner_id]['lunch'])
                if values['status'] == 'Очередь' and examiner:
                    count_student = examiner_dict[examiner_id]['count_students'] + 1
                    new_examiner = {
                        'student_id' : student_id,
                        'current_student' : values['name'],
                        'count_students' : count_student
                    }
                    student = student_id
                    update_dict(examiner_id, examiner_dict, new_examiner)
                    new_student = {
                        'examiner' : examiner_dict[examiner_id]['name']
                    }
                    update_dict(student_id, student_dict, new_student)
                    flag = True
                    break
        if flag:        
            simulated_exam(examiner_id, student, student_dict, examiner_dict, questions_dict)
            
                    
            
def logic(students, examiners, questions):
    # Задаем время сдачи студента
    work_students(students)
    # Создаем изменяемые в процессе списка
    manager = Manager()
    student_dict = manager.dict()
    examiner_dict = manager.dict()
    questions_dict = manager.dict()
    filling_examiner_dict(examiners, examiner_dict)
    filling_student_dict(students, student_dict)
    filling_question_dict(questions, questions_dict)
    # Запуск процессов
    lock = manager.Lock()
    start_time = time.time()
    stop_event = Event()
    p = Process(target = update_console, args = (start_time, student_dict, examiner_dict, lock, stop_event))
    p.daemon = True
    p.start()
    processes = []
    j = Process(target = check_lunch, args = (start_time, examiner_dict, lock, stop_event))
    j.start()
    for id in examiner_dict.keys():
        p = Process(target = worker, args =(id, student_dict, examiner_dict, questions_dict, lock, stop_event)) # Добавить список(словарь) результата
        p.start()
        processes.append(p)  
    
    for i in processes:
        i.join() 
    stop_event.set()
    
    result_dict = filling_result_dict(examiner_dict, student_dict, questions_dict)
    
    table(start_time, student_dict, examiner_dict, True)
    result(result_dict)