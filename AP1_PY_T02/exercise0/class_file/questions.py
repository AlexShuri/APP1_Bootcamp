class Question:

    def __init__(self, question):
        self.question = question

    def get_words(self):
        return self.question.split()

    def __repr__(self):
        return self.question.strip()