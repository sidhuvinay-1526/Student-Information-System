import tkinter as tk
from tkinter import ttk, messagebox


class StudentForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Information System")
        self.root.geometry("700x650")

        self.data = {}

        self.frames = []

        self.create_phase1()
        self.create_phase2()
        self.create_phase3()
        self.create_phase4()

        self.show_frame(0)

    def hide_all(self):
        for frame in self.frames:  
            frame.pack_forget()

    def show_frame(self, index):
        self.hide_all()
        self.frames[index].pack(fill="both", expand=True, padx=20, pady=20)

    # ---------------- PHASE 1 ----------------

    def create_phase1(self):
        frame = tk.Frame(self.root)
        self.frames.append(frame)

        tk.Label(frame, text="PHASE 1 - PERSONAL INFORMATION",
                 font=("Arial", 16, "bold")).pack(pady=10)

        self.name = self.create_entry(frame, "Full Name")
        self.age = self.create_entry(frame, "Age")
        self.sex = self.create_entry(frame, "Sex")
        self.caste = self.create_entry(frame, "Caste")
        self.aadhar = self.create_entry(frame, "Demo Aadhaar Number")
        self.pan = self.create_entry(frame, "Demo PAN Number")
        self.mobile = self.create_entry(frame, "Mobile Number")
        self.email = self.create_entry(frame, "Email Address")
        self.address = self.create_entry(frame, "Address")

        tk.Button(frame, text="Next",
                  command=lambda: self.show_frame(1),
                  bg="blue", fg="white").pack(pady=20)

    # ---------------- PHASE 2 ----------------

    def create_phase2(self):
        frame = tk.Frame(self.root)
        self.frames.append(frame)

        tk.Label(frame, text="PHASE 2 - EDUCATIONAL INFORMATION",
                 font=("Arial", 16, "bold")).pack(pady=10)

        self.school = self.create_entry(frame, "School Name")
        self.college = self.create_entry(frame, "College Name")
        self.qualification = self.create_entry(frame, "Highest Qualification")
        self.tenth = self.create_entry(frame, "10th Percentage")
        self.twelfth = self.create_entry(frame, "12th Percentage")
        self.degree = self.create_entry(frame, "Degree Percentage / CGPA")
        self.skills = self.create_entry(frame, "Skills")

        button_frame = tk.Frame(frame)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Back",
                  command=lambda: self.show_frame(0)).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Next",
                  command=lambda: self.show_frame(2),
                  bg="blue", fg="white").grid(row=0, column=1, padx=10)

    # ---------------- PHASE 3 ----------------

    def create_phase3(self):
        frame = tk.Frame(self.root)
        self.frames.append(frame)

        tk.Label(frame, text="PHASE 3 - HEALTH INFORMATION",
                 font=("Arial", 16, "bold")).pack(pady=10)

        self.blood = self.create_entry(frame, "Blood Group")
        self.height = self.create_entry(frame, "Height")
        self.weight = self.create_entry(frame, "Weight")
        self.allergy = self.create_entry(frame, "Any Allergies")
        self.disease = self.create_entry(frame, "Any Medical Condition")
        self.disability = self.create_entry(frame, "Disability (if any)")
        self.emergency = self.create_entry(frame, "Emergency Contact Number")

        button_frame = tk.Frame(frame)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Back",
                  command=lambda: self.show_frame(1)).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Next",
                  command=lambda: self.show_frame(3),
                  bg="blue", fg="white").grid(row=0, column=1, padx=10)

    # ---------------- PHASE 4 ----------------

    def create_phase4(self):
        frame = tk.Frame(self.root)
        self.frames.append(frame)

        tk.Label(frame, text="PHASE 4 - PAYMENT INFORMATION",
                 font=("Arial", 16, "bold")).pack(pady=10)

        self.bank = self.create_entry(frame, "Bank Name")
        self.account = self.create_entry(frame, "Demo Account Number")
        self.ifsc = self.create_entry(frame, "IFSC Code")
        self.payment = self.create_entry(frame, "Payment Method")
        self.fees = self.create_entry(frame, "Fees Paid")
        self.transaction = self.create_entry(frame, "Demo Transaction ID")

        button_frame = tk.Frame(frame)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Back",
                  command=lambda: self.show_frame(2)).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Submit",
                  command=self.submit,
                  bg="green", fg="white").grid(row=0, column=1, padx=10)

    # ---------------- ENTRY ----------------

    def create_entry(self, parent, label):
        frame = tk.Frame(parent)
        frame.pack(fill="x", pady=5)

        tk.Label(frame, text=label, width=25, anchor="w").pack(side="left")

        entry = tk.Entry(frame, width=40)
        entry.pack(side="left", padx=10)

        return entry

    # ---------------- SUBMIT ----------------

    def submit(self):

        info = f"""
================ STUDENT INFORMATION ================

PERSONAL INFORMATION
--------------------
Name : {self.name.get()}
Age : {self.age.get()}
Sex : {self.sex.get()}
Caste : {self.caste.get()}
Demo Aadhaar : {self.aadhar.get()}
Demo PAN : {self.pan.get()}
Mobile : {self.mobile.get()}
Email : {self.email.get()}
Address : {self.address.get()}

EDUCATIONAL INFORMATION
-----------------------
School : {self.school.get()}
College : {self.college.get()}
Qualification : {self.qualification.get()}
10th Marks : {self.tenth.get()}
12th Marks : {self.twelfth.get()}
Degree : {self.degree.get()}
Skills : {self.skills.get()}

HEALTH INFORMATION
------------------
Blood Group : {self.blood.get()}
Height : {self.height.get()}
Weight : {self.weight.get()}
Allergies : {self.allergy.get()}
Medical Condition : {self.disease.get()}
Disability : {self.disability.get()}
Emergency Contact : {self.emergency.get()}

PAYMENT INFORMATION
-------------------
Bank Name : {self.bank.get()}
Demo Account Number : {self.account.get()}
IFSC : {self.ifsc.get()}
Payment Method : {self.payment.get()}
Fees Paid : {self.fees.get()}
Demo Transaction ID : {self.transaction.get()}

=====================================================
"""

        with open("student_information.txt", "w", encoding="utf-8") as file:
            file.write(info)

        messagebox.showinfo(
            "Success",
            "Form submitted successfully!\n\nData saved in student_information.txt"
        )


root = tk.Tk()
app = StudentForm(root)
root.mainloop()
