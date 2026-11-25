class Person():
    def __init__(self,name):
        self.name = name 

    def speak(self):
        print(f"I am {self.name}")

class CollegeStudent(Person):
    def __init__(self, name,college):
        super().__init__(name)
        self.college = college 

    def study(self):
        print(f"{self.name} studies at {self.college}")

class EngineeringStudent(CollegeStudent):
    def __init__(self, name, college,branch):
        super().__init__(name, college)
        self.branch = branch

    def profile(self):
        print(f"{self.name} is doing a {self.branch} Engineering at {self.college}")

es = EngineeringStudent("Karan","COEP Pune","Computer")
es.speak()
es.study()
es.profile()




