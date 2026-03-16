from prettytable import PrettyTable
import os
import time

def clear_console():
    command = "cls" if os.name == "nt" else "clear"
    os.system(command)

        
def update_console(start_time, student_dict, examiner_dict, lock,  stop_event):
    os.environ['TERM'] = 'xterm'
    while not stop_event.is_set():
        flag = False
        with lock:
            for student_values in student_dict.values():
                if student_values['status'] == 'Очередь':
                    flag = True
                    break
        if flag:
            clear_console()
            table(start_time, student_dict, examiner_dict, False)
            time.sleep(0.01)
        else:
            clear_console()
            table(start_time, student_dict, examiner_dict, True)
    
def student_status_table(student_dict):
    status_table = PrettyTable()
    status_table.field_names =  ['Студент','Статус']
    good = list()
    fail = list()
    que = list()
    count_queue = 0
    for studnt_id, values in student_dict.items():
        if values['status'] == 'Очередь':
           que.append([values['name'], values['status']])
           count_queue += 1
        elif values['status'] == 'Cдал':
            good.append([values['name'], values['status']])         
        elif values['status'] == 'Провалил':
            fail.append([values['name'], values['status']])
    for i in que:
        status_table.add_row([i[0], i[1]])
    for i in good:
        status_table.add_row([i[0], i[1]])
    for i in fail:
        status_table.add_row([i[0], i[1]])
    print(status_table)
    return count_queue

def exam_examiner_table(examiner_dict):
    examiner_table = PrettyTable()
    examiner_table.field_names = ['Экзаминатор', 'Текущий студент', 'Всего студентов', 'Завалил', 'Время работы']
    for examiner_id, values in examiner_dict.items():
        examiner_table.add_row([values['name'], values['current_student'], values['count_students'], values['fail'], f"{(values['work_time']):.2f}"])
    print(examiner_table)
    
def result_examiner_table(examiner_dict):
    result_examiner = PrettyTable()
    result_examiner.field_names = ['Экзаменатор', 'Всего студентов', 'Завалил', 'Время работы']
    for keys, values in examiner_dict.items():
        result_examiner.add_row([values['name'], values['count_students'], values['fail'], f"{(values['work_time']):.2f}"])
    print(result_examiner)

def table(start_time, student_dict, examiner_dict, flag):
    clear_console()
    count_queue = student_status_table(student_dict)
    if  not flag:
        exam_examiner_table(examiner_dict)
        print(f"Осталось в очереди {count_queue} из {len(student_dict)}")
        print(f"Время с начала экзамена: {(time.time() - start_time):.2f}")
    if flag:
        result_examiner_table(examiner_dict)
        
def result(result_dict):
    print(f"Время с момента начала экзамена и до момента и его завершения:{(result_dict['time']):.2f} ")
    print(f"Имена лучших студентов: {result_dict['name_top_student']}")
    print(f"Имена лучших экзаменаторов: {result_dict['name_top_examiner']}")
    print(f"Имена студентов, которых после экзамена отчислят: {result_dict['name_delete_student']}")
    print(f"Лучшие вопросы: {result_dict['top_question']}")
    print(f"Вывод: {result_dict['result']}")