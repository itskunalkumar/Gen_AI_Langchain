from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name:str
    age:Optional[int] = None
    email:EmailStr
    cgpa:float = Field(gt=0, lt = 10, description='A decimal value representing the cgpa of the student')
    
new_student = {'name':'Kunal','email':'abc@gmail.com','age':25, 'cgpa':5.0}

student = Student(**new_student)

student_dict = dict(student)
print(student_dict['age'])

student_json = student.model_dump_json()