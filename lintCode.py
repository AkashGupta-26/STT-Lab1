import math

def add(a, b):
    return a + b

def neverCalled(a, b):
    return a * b

class myClass:
    def __init__(self, value):
        self.value = value

    def getValue(self):
        return self.value

    def update(self, newValue):
        self.value = newValue

    def double(self):
        self.value *= 2

    def printValue(self):
        print(self.value)
        
class myClass2:
    def __init__(self, value1, value2):
        self.value1 = value1
        self.value2 = value2
    
    def updateValues(self, newValue1, newValue2):
        self.value1 = newValue1
        self.value2 = newValue2

    def printValues(self):
        print(self.value1, self.value2)

mc = myClass(10)
mc.double()
mc.printValue()
mc.update(20)
mc.printValue()

mc2 = myClass2(30, 40)
mc2.printValues()
mc2.updateValues(50, 60)
mc2.printValues()