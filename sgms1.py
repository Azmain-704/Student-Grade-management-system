student=[]

def add_student():
    subjects={}
    name=input("name: ")
    id=int(input("ID :"))
    subject_num=int(input("What is the number of subject: "))
    for i in range(subject_num):
        subject=input("Name of subject: ")
        mark=float(input("Marks of the subject: "))
        subjects[subject]=mark
    student_data={
        "name":name,
        "ID":id,
        "subjects":subjects
    }
    student.append(student_data)


def show_student():
    print("!------------------------------!")
    if len(student)==0:
        print("No Student Found!")
        return
    for i in student:
        print("Name: ",i["name"])
        print("ID: ",i["ID"])

        for subject,mark in i["subjects"].items():
            print(subject,":",mark)

        print("!------------------------------!")
def search_student():
    if len(student)==0:
        print("NO student found...")
        return
    
    desired_id=int(input("What is the ID of the student that you want to his/her info:"))
    for i in student:
        if(desired_id == i["ID"]):
            print("Name: ",i["name"])
            print("ID: ",i["ID"])
            for sub,mar in i["subjects"].items():
                print(sub,":", mar)

def mark_change():
    asked_id=int(input("ID: "))
    for i in student:
        if(asked_id==i["ID"]):
            updated_subject=input("Which subject do you want to change: ")
            if updated_subject in i["subjects"]:
                i["subjects"][updated_subject] = int(input("Marks: "))
            else:
                print("subject not found!...")
                
                 





while True:
    print("1.Add Student.")
    print("2.Show Student info.")
    print("3.Search Student")
    print("4.Update marks")
    choice=int(input("1 or 2 or 3 or 4: "))
    if choice==1:
        add_student()
    elif choice==2:
        show_student()
    elif choice==3:
        search_student()
    elif choice==4:
        mark_change()
    else:
        break


    

