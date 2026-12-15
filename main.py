class Expression:
    def __init__(self, expression):
        self.expression = expression
        self.tokens = self.tokeniser(self.expression)
        self.token_classifier()
        self.token_organizer()
        print("__" * 20)
        print(self.organized_tokens[0])
        self.res = self.organized_tokens[0].res()
        Operation.counter = 1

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


        for i in range(3, 0, -1):
            if i == 3:
                action = True
                index = len(self.classified_tokens) - 1
                while action:
                    action = False

                    token = self.classified_tokens[index]
                    if type(token) is type(Operator('+')):
                        if token.order == i:
                            prenum = self.classified_tokens[index - 1]
                            postnum = self.classified_tokens[index + 1]
                            operation = Operation(prenum, token, postnum)
                            organized_tokens += self.classified_tokens[:index - 1]
                            organized_tokens.append(operation)
                            organized_tokens += self.classified_tokens[index + 2:]
                            self.classified_tokens = organized_tokens
                            organized_tokens = []
                            action = True
                            index = len(self.classified_tokens)
                    index = index - 1

                    if index > 0:
                        action = True
                    else:
                        index = len(self.classified_tokens) - 1

            else:
                action = True
                index = 0
                while action:
                    action = False

                    token = self.classified_tokens[index]
                    if type(token) is type(Operator('+')):
                        if token.order == i:
                            prenum = self.classified_tokens[index - 1]
                            postnum = self.classified_tokens[index + 1]
                            operation = Operation(prenum, token, postnum)
                            organized_tokens += self.classified_tokens[:index-1]
                            organized_tokens.append(operation)
                            organized_tokens += self.classified_tokens[index+2:]
                            self.classified_tokens = organized_tokens
                            organized_tokens = []
                            action = True
                            index =-1
                    index = index + 1

                    if index < len(self.classified_tokens):
                        action = True
                    else:
                        index = 0
        self.organized_tokens = self.classified_tokens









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
        return f"(operator: {str(self.operator)} with order: {str(self.order)} with direction: {str(self.direction)})"

class Number(Token):
    def __init__(self, number):
        super().__init__("number")
        self.number = number
    def __repr__(self):
        return f"(Number: {str(self.number)})" if self.mode == "number" else None



class Operation(Number):
    counter = 1
    def __init__(self, firstooperand, operator, secondooperand):
        Token.__init__(self, "operation")
        self.firstoperand = firstooperand
        self.operator = operator
        self.secondooperand = secondooperand

    def __repr__(self):
        return f"({self.firstoperand} {self.operator.operator} {self.secondooperand})"

    def res(self):
        if type(self.firstoperand) == type(Operation(1,'+', 1)):
            self.firstoperand = self.firstoperand.res()
        if type(self.secondooperand) == type(Operation(1,'+', 1)):
            self.secondooperand = self.secondooperand.res()

        print("__" * 10 + f"{self.counter}" + "__" * 10)
        Operation.counter += 1
        print(self.firstoperand, self.operator, self.secondooperand)
        if not type(self.firstoperand) == type(1.1):
            self.firstoperand = self.firstoperand.number
        if not type(self.secondooperand) == type(1.1):
            self.secondooperand = self.secondooperand.number

        print(self.firstoperand, self.operator.operator, self.secondooperand)
        result = self.functionmapper(self.firstoperand, self.operator, self.secondooperand)
        print(result)
        print("__" * 20)
        return result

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
        if not type(firstoperator) == type(1.1):
            firstoperator = firstoperator.number
        if not type(secondooperand) == type(1.1):
            secondooperand = secondooperand.number
        return mapper[operator.operator](firstoperator, secondooperand)

commonexps = {"+":"PLUS", "-":"MINUS", "*":"MULTIPLY", "/":"DIVIDE", "^":"POWER"}

if __name__ == "__main__":
    # a = Expression("2 ^ 5 ^ 3")
    # b = Expression("2 * 7 ^ 2 ^ 2 + 1 / 2")
    exp = Expression(input("Expression: "))
