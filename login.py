
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
def add_member():
    window = Toplevel()
    window.title("Add Member")
    window.geometry("400x400")

    Label(window, text="Member Name").pack()
    name_entry = Entry(window)
    name_entry.pack()

    Label(window, text="Age").pack()
    age_entry = Entry(window)
    age_entry.pack()

    Label(window, text="Gender").pack()
    gender_entry = Entry(window)
    gender_entry.pack()

    Label(window, text="Phone").pack()
    phone_entry = Entry(window)
    phone_entry.pack()

    Label(window, text="Join Date (YYYY-MM-DD)").pack()
    date_entry = Entry(window)
    date_entry.pack()

    def save_member():
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="gymmanagement"
        )

        cursor = conn.cursor()

        query = """
        INSERT INTO members
        (name, age, gender, phone, join_date)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            name_entry.get(),
            age_entry.get(),
            gender_entry.get(),
            phone_entry.get(),
            date_entry.get()
        )

        cursor.execute(query, values)
        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Member Added Successfully"
        )

    Button(
        window,
        text="Save",
        command=save_member
    ).pack(pady=10)

def view_members():
    window = Toplevel()
    window.title("Members List")
    window.geometry("800x400")

    tree = ttk.Treeview(
        window,
        columns=("ID", "Name", "Age", "Gender", "Phone", "Join Date"),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Gender", text="Gender")
    tree.heading("Phone", text="Phone")
    tree.heading("Join Date", text="Join Date")

    tree.column("ID", width=50)
    tree.column("Name", width=150)
    tree.column("Age", width=60)
    tree.column("Gender", width=80)
    tree.column("Phone", width=120)
    tree.column("Join Date", width=120)

    tree.pack(fill=BOTH, expand=True)

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="gymmanagement"
    )

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM members")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", END, values=row)

    conn.close()

def attendance():
    window = Toplevel()
    window.title("Attendance")
    window.geometry("400x300")

    Label(window, text="Member ID").pack()
    member_id_entry = Entry(window)
    member_id_entry.pack()

    Label(window, text="Date (YYYY-MM-DD)").pack()
    date_entry = Entry(window)
    date_entry.pack()

    def mark_attendance():
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="gymmanagement"
        )

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO attendance(member_id, attendance_date) VALUES(%s,%s)",
            (member_id_entry.get(), date_entry.get())
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Attendance Marked Successfully"
        )

    Button(
        window,
        text="Mark Attendance",
        command=mark_attendance
    ).pack(pady=10)
def payments():
    window = Toplevel()
    window.title("Payments")
    window.geometry("400x300")

    Label(window, text="Member ID").pack()
    member_id_entry = Entry(window)
    member_id_entry.pack()

    Label(window, text="Amount").pack()
    amount_entry = Entry(window)
    amount_entry.pack()

    Label(window, text="Payment Date (YYYY-MM-DD)").pack()
    date_entry = Entry(window)
    date_entry.pack()
    Button(window, text="Save Payment", command=save_payment).pack(pady=10)


# ← Press Enter here

def search_member():
    window = Toplevel()
    window.title("Search Member")
    window.geometry("300x200")

    Label(window, text="Member ID").pack(pady=5)

    member_id_entry = Entry(window)
    member_id_entry.pack()

    def find_member():
        conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="gymmanagement"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM members WHERE member_id=%s",
        (member_id_entry.get(),)
    )

    member = cursor.fetchone()

    conn.close()

    if member:
        messagebox.showinfo(
            "Member Found",
            f"ID: {member[0]}\n"
            f"Name: {member[1]}\n"
            f"Age: {member[2]}\n"
            f"Gender: {member[3]}\n"
            f"Phone: {member[4]}\n"
            f"Join Date: {member[5]}"
        )
    else:
        messagebox.showerror("Error", "Member Not Found")
        Button(window,text="Search",command=find_member).pack(pady=10)

    def save_payment():
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="gymmanagement"
        )

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO payments(member_id, amount, payment_date) VALUES(%s,%s,%s)",
            (
                member_id_entry.get(),
                amount_entry.get(),
                date_entry.get()
            )
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Payment Added Successfully"
        )

    Button(
        window,
        text="Save Payment",
        command=save_payment
    ).pack(pady=10)
def login():

    username = username_entry.get()
    password = password_entry.get()

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="gymmanagement"
    )

    cursor = conn.cursor()

    query = "SELECT * FROM Users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    conn.close()

    if result:
        messagebox.showinfo("Success", "Login Successful")

        dashboard = Toplevel()
        dashboard.title("Gym Dashboard")
        dashboard.geometry("500x400")

        Label(
            dashboard,
            text="Gym Management Dashboard",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        Button(dashboard, text="Add Member", width=20, command=add_member).pack(pady=10)
        Button(dashboard,text="View Members",width=20,command=view_members).pack(pady=10)
        Button(dashboard, text="Attendance", width=20,command=attendance).pack(pady=10)
        Button(dashboard,text="Payments",width=20,command=payments).pack(pady=10)
        Button(dashboard,text="Search Member", width=20,command=search_member).pack(pady=10)

    else:
        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )






root = Tk()
root.title("Gym Management Login")
root.geometry("400x300")

Label(root, text="Username").pack()

username_entry = Entry(root)
username_entry.pack()

Label(root, text="Password").pack()

password_entry = Entry(root, show="*")
password_entry.pack()

Button(root, text="Login", command=login).pack(pady=20)

root.mainloop()



