from tkinter import *
from tkinter import ttk,messagebox
import mysql.connector
con=mysql.connector.connect(
    host="localhost",
    user="root",
    database="student",
    password=""
)
root=Tk()
#variables
roll_var=StringVar()
name_var=StringVar()
course_var=StringVar()
sem_var=StringVar()
phone_var=StringVar()
#**************************************************************
def add_student():
    name = name_var.get()
    course = course_var.get()
    sem = sem_var.get()
    phone = phone_var.get()

    query = "INSERT INTO data(name,course,semester,phone_no) VALUES(%s,%s,%s,%s)"
    values = (name, course, sem, phone)

    cursor.execute(query, values)
    con.commit()

    roll = cursor.lastrowid

    table.insert("", END, values=(roll, name, course, sem, phone))

    messagebox.showinfo("Success", "Student Added")
#*************************************************************
def search_student():
    roll = roll_var.get()

    cursor.execute("SELECT * FROM data WHERE roll_no=%s", (roll,))
    row = cursor.fetchone()

    if row:
        name_var.set(row[1])
        course_var.set(row[2])
        sem_var.set(row[3])
        phone_var.set(row[4])
    else:
        messagebox.showinfo("Not Found","Student not found")
#*************************************************************
def clear_data():
    roll_var.set("")
    name_var.set("")
    course_var.set("")
    sem_var.set("")
    phone_var.set("")
#*************************************************************
def update_student():
    roll = roll_var.get()

    query = """UPDATE data 
               SET name=%s,course=%s,semester=%s,phone_no=%s 
               WHERE roll_no=%s"""

    values = (
        name_var.get(),
        course_var.get(),
        sem_var.get(),
        phone_var.get(),
        roll
    )

    cursor.execute(query,values)
    con.commit()

    messagebox.showinfo("Updated","Student Updated")
#*************************************************************
def delete_student():
    roll = roll_var.get()

    cursor.execute("DELETE FROM data WHERE roll_no=%s",(roll,))
    con.commit()

    messagebox.showinfo("Deleted","Student deleted")
#*************************************************************
cursor=con.cursor()
Label(root,
      text="Student Management System",
      font=("Arial",18,"bold")
).pack(pady=20)
root.geometry("700x700")
root.resizable(False,False)
Label(root,text="Student Management System")
Label(root,text="Roll no.").place(x=150,y=70)
Entry(root,textvariable=roll_var,width="50").place(x=230,y=70)
Label(root,text="Name ").place(x=150,y=100)
Entry(root,textvariable=name_var,width="50").place(x=230,y=100)
Label(root,text="Course").place(x=150,y=130)
Entry(root,textvariable=course_var,width="50").place(x=230,y=130)
Label(root,text="Semester").place(x=150,y=160)
Entry(root,textvariable=sem_var,width="50").place(x=230,y=160)
Label(root,text="Phone ").place(x=150,y=190)
Entry(root,textvariable=phone_var,width="50").place(x=230,y=190)
#***************************************************
Button(root, text="Add", width=12, command=add_student).place(x=130, y=280)
Button(root, text="Search", width=12, command=search_student).place(x=240,y=280)
Button(root, text="Clear", width=12, command=clear_data).place(x=570,y=280)
Button(root, text="Delete", width=12, command=delete_student).place(x=460,y=280)
Button(root, text="Update", width=12, command=update_student).place(x=350,y=280)
#******************************************************
table=ttk.Treeview(
    root,
    columns=("Roll","Name","Course","Semester","Phone"),
    show="headings"
)

table.heading("Roll", text="Roll No")
table.heading("Name", text="Name")
table.heading("Course", text="Course")
table.heading("Semester", text="Semester")
table.heading("Phone", text="Phone")

table.column("Roll", width=30)
table.column("Name", width=80)
table.column("Course", width=80)
table.column("Semester", width=80)
table.column("Phone", width=150)

table.place(x=30, y=340, width=620, height=220)
cursor=con.cursor()
print("Connected to MySQL")
root.mainloop()