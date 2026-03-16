import random

class Student:

    def __init__(self, name, gender, status="Очередь"):
        self.name = name
        self.gender = gender
        self.status = status
        self.examiner = None
        self.work_time = 0.0
        self.question = None

    def answer(self, question):
        words = question.get_words()
        u = 1.618
        answer_list = list()
        result = 1.0
        for i in range(len(words) - 1):
            temp = result / u
            answer_list.append(temp)
            result -= temp
        answer_list.append(result)
        if self.gender == "Ж":
            answer_list.reverse()
        result_list = random.choices(words, answer_list)
        return result_list

