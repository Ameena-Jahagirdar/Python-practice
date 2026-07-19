
# OOPS:Bro code.

class school:
    def __init__(self,name,medium,adress):
      self.name = name
      self.medium = medium
      self.adress = adress

school1 = school('st.josephs','eng','circle')

print(school1.name)
print(school1.medium)


class Student:
   
   class_year = 2023
   num_student = 0

   def __init__(self,name,age):
      self.name = name
      self.age = age
      Student.num_student += 1

student1 = Student('Anam',8)
student2 = Student('Ameena',19)
student3 = Student('Amaan',16)

print(f" The passing year of this batch is {Student.class_year} and {student1.name} was the topper")


from car import Car

car3 = Car('wolswagon',2027)
print(car3.year)
