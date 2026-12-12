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
        last_operator_token = None

        for i in range(1, 4):
            print(i)
            for token in self.classified_tokens:
                print(last_number_token, last_operator_token)
                if type(token) == Number:
                    if last_operator_token is None or last_operator_token.order != i or last_number_token is None:
                        last_number_token = token
                    else:
                        tmp = Operation(last_number_token, last_operator_token, token)
                        organized_tokens.append(tmp)

                elif type(token) == Operator:
                    last_operator_token = token
        self.organized_tokens = organized_tokens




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


class Operation:
    def __init__(self, firstooperand, operator, secondooperand):
        self.firstoperand = firstooperand
        self.operator = operator
        self.secondooperand = secondooperand

    def res(self):
        if type(self.firstoperand) == type(Operation(1,'+', 1)):
            self.firstoperand = self.firstoperand.res()
        if type(self.secondooperand) == type(Operation(1,'+', 1)):
            self.secondooperand = self.secondooperand.res()
        return self.functionmapper(self.firstoperand, self.operator, self.secondooperand)

    @staticmethod
    def add(first, second):
        return first + second

    @staticmethod
    def sub(first, second):
        return first - second

    @staticmethod
    def mul(first, second):
        return first * second

    @staticmethod
    def div(first, second):
        if second == 0:
            raise ZeroDivisionError
        return first / second

    @staticmethod
    def pow(first, second):
        return first**second



    def functionmapper(self, firstoperator, operator, secondooperand):
        mapper = {"+":self.add, "-":self.sub, "*":self.mul, "/":self.div, "^":self.pow}
        return mapper[operator](firstoperator, secondooperand)













commonexps = {"+":"PLUS", "-":"MINUS", "*":"MULTIPLY", "/":"DIVIDE", "^":"POWER"}

if __name__ == "__main__":
    a = Expression("2 ^ 5 ^ 3")
    print(a)
    print(a.tokens)
    print(a.classified_tokens)
    print(a.organized_tokens)
