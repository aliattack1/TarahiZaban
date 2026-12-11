from _ast import operator


class Expression:
    def __init__(self, expression):
        self.expression = expression
        self.tokens = self.tokeniser(self.expression)
        self.token_classifier()
        self.token_organizer()

    def __repr__(self):
        return self.expression + str(self.tokens) + str(self.classified_tokens)

    @staticmethod
    def tokeniser(expression):
        return expression.split(" ")

    def token_classifier(self):
        classified_tokens = []
        for token in self.tokens:
            if token.isdigit():
                classified_tokens.append(Number(float(token)))
            else:
                classified_tokens.append(Operator(token))
        self.classified_tokens = classified_tokens

    def token_organizer(self):
        organized_tokens = []
        last_number_token = None
        for token in self.classified_tokens:
            pass







class Token:
    def __init__(self, mode):
        self.mode = mode

class Operator(Token):
    def __init__(self, operator):
        super().__init__("operator")
        self.operator = operator
        order_mapper = {"+":1, "-":1, "*":2, "/":2, "^":3}
        direction_mapper = {"+":"l", "-":"l", "*":"l", "/":"l", "^":"r"}
        self.order = order_mapper.get(self.operator)
        self.direction = direction_mapper.get(self.operator)

    def __repr__(self):
        return str(self.operator) + str(self.order) + str(self.direction)

class Number(Token):
    def __init__(self, number):
        super().__init__("number")
        self.number = number
    def __repr__(self):
        return str(self.number)

















commonexps = {"+":"PLUS", "-":"MINUS", "*":"MULTIPLY", "/":"DIVIDE", "^":"POWER"}

if __name__ == "__main__":
    print(Expression("2 ^ 5 ^ 3"))
    print("2 ^ (5 ^ 3)")
