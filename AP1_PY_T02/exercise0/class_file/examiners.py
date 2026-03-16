import random
# Класс преподователя
class Examiner:
    # name - имя
    # mood - настроение
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender
        self.mood = None
        self.lunch_time = 0.0
        self.fail = 0
        self.work_time = 0.0
        self.lunch = False
        self.count_students = 0

    def generate_mood(self):
        rand = random.random()
        if rand <= 0.125:
            return "Bad"
        elif rand <= 0.375:
            return "Good"
        else:
            return "Neutral"

    @staticmethod
    def generate_lunch():
        rand = random.randint(12, 18)
        return rand
    
    @staticmethod
    def generate_answer(question):
        result_list = list()
        question_words = question.get_words()
        result = random.choice(question_words)
        result_list.append(result)
        possible_answer = [w for w in question_words if w != result]
        while possible_answer and random.random() < 0.33:
            result = random.choice(possible_answer)
            result_list.append(result)
            possible_answer.remove(result)
        return result_list
        
