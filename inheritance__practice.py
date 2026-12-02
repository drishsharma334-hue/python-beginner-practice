class person :
    def __init__(self,name,age):
      self.name = name
      self.age = age
    def display_person(self):
      print("name:",self.name)
      print("age:",self.age)
class student(person):
    def __init__(self,name,age,usn,marks):
      super().__init__(name,age)
      self.usn = usn
      self.marks = marks
    def display_student(self):
      print("usn:",self.usn)
      print("marks:",self.marks)

s = student("rahul",19,"wa26cs301",85)
s.display_person()
s.display_student()
