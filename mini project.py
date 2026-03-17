students= {}
def add_student(name,marks):
    students[name]= marks
    print("Students added")
def display_students():
    for name, marks in students.items():
        print(name,":",marks)
add_student("Divya",100)
add_student("Joyce",97)
add_student("Rupashree",98)
display_students()