# Exercise 1
class Pet:
    def __init__(self, pName, pAnimal, pAge):
        self.Name = pName
        self.Animal = pAnimal
        self.Age = pAge


# Exercise 2
class Rectangle:
    def __init__(self, pWidth, pHeight):
        self.Width = pWidth
        self.Height = pHeight

    def Area(self):
        return self.Width * self.Height

    def Perimeter(self):
        return 2 * (self.Width + self.Height)


# Exercise 3
class Counter:
    def __init__(self):
        self.Count = 0

    def Increase(self):
        self.Count = self.Count + 1

    def Decrease(self):
        if self.Count > 0:
            self.Count = self.Count - 1

    def Reset(self):
        self.Count = 0


# Exercise 4
class Student:
    def __init__(self, pName, pScore):
        self.Name = pName
        self.Score = pScore

    def HasPassed(self):
        if self.Score >= 50:
            return True
        else:
            return False

    def Grade(self):
        if self.Score >= 80:
            return "A"
        elif self.Score >= 60:
            return "B"
        elif self.Score >= 40:
            return "C"
        else:
            return "U"

    def Report(self):
        return self.Name + " scored " + str(self.Score) + " (" + self.Grade() + ")"


# Exercise 5
class BankAccount:
    def __init__(self, pOwner):
        self.Owner = pOwner
        self.Balance = 0

    def Deposit(self, pAmount):
        if pAmount > 0:
            self.Balance = self.Balance + pAmount
            return True
        else:
            return False

    def Withdraw(self, pAmount):
        if pAmount > 0 and pAmount <= self.Balance:
            self.Balance = self.Balance - pAmount
            return True
        else:
            return False
