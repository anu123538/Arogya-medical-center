import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime

class HMSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hospital Management System")
        self.geometry("800x600")
        self.frames = {}

        for F in (LoginPage, DashboardPage, PatientManagementPage,DoctorManagementPage,DoctorsonDutyTodayPage):
            page_name = F.__name__
            frame = F(parent=self, controller=self)
            self.frames[page_name] = frame
            frame.place(relwidth=1, relheight=1)

        self.show_frame("LoginPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()


# ------------------- Login Page ------------------------

class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Load original image once
        self.original_image = Image.open("login_bg.jpg")
        self.bg_label = tk.Label(self)
        self.bg_label.place(relwidth=1, relheight=1)

        # Bind resize event to update background
        self.bind("<Configure>", self.resize_bg)

        # Login widgets
        tk.Label(self, text="Login", font=("Times New Roman", 29), bg="#ec12ab").pack(pady=50)
        tk.Label(self, text="Username", font=("Times New Roman", 24),bg="#ffffff").pack()
        self.username_entry = tk.Entry(self,width=20,font=("Times New Roman", 24))
        self.username_entry.pack(pady=10, padx=20)  # adds vertical padding 5 and horizontal padding 20

        tk.Label(self, text="Password", font=("Times New Roman", 24),bg="#ffffff").pack()
        self.password_entry = tk.Entry(self, show="*",width=20,font=("Times New Roman", 24))
        self.password_entry.pack(pady=10, padx=20)  # adds vertical padding 5 and horizontal padding 20


        tk.Button(self, text="Login", bg="#007BFF", fg="white", 
          font=("Times New Roman", 24) ,command=self.check_login).pack(pady=20)

    def resize_bg(self, event):
        # Resize image to current frame size
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username == "admin" and password == "password":
            self.controller.show_frame("DashboardPage")
        else:
            messagebox.showerror("Error", "Invalid username or password")


# ------------------- Dashboard Page ------------------------

class DashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.original_image = Image.open("dashboard_bg.jpg")
        self.bg_label = tk.Label(self)
        self.bg_label.place(relwidth=1, relheight=1)
        self.bind("<Configure>", self.resize_bg)

        tk.Label(self, text="Dashboard", font=("Times New Roman", 29), bg="#ec12ab").pack(pady=50)
        tk.Button(self, text="Patient Management",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24),command=lambda: controller.show_frame("PatientManagementPage")).pack(pady=30)
        tk.Button(self, text="Doctor Management", bg="#007BFF", fg="white", 
          font=("Times New Roman", 24), 
          command=lambda: self.controller.show_frame("DoctorManagementPage")
         ).pack(pady=30)

        tk.Button(self, text="Doctors on Duty Today",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24) ,command=lambda: controller.show_frame("DoctorsonDutyTodayPage")).pack(pady=30)
        tk.Button(self, text="Logout",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24) , command=lambda: controller.show_frame("LoginPage")).pack(pady=30)

    def resize_bg(self, event):
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

    def not_implemented(self):
        messagebox.showinfo("Info", "This feature is not implemented yet")


# ------------------- Patient Management Page ------------------------

class PatientManagementPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.patients = []

        self.original_image = Image.open("add_patient_bg.jpg")
        self.bg_label = tk.Label(self)
        self.bg_label.place(relwidth=1, relheight=1)
        self.bind("<Configure>", self.resize_bg)

        tk.Label(self, text="Patient Management", font=("Times New Roman", 29), bg="#ec12ab").pack(pady=30)
        tk.Button(self, text="Add Patient",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24), command=self.add_patient).pack(pady=10)
        tk.Button(self, text="View Patients",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24), command=self.view_patients).pack(pady=10)
        tk.Button(self, text="Back to Dashboard", bg="#007BFF", fg="white", 
          font=("Times New Roman", 24),command=lambda: controller.show_frame("DashboardPage")).pack(pady=20)

        self.info_label = tk.Label(self, text="", fg="green", bg="#ffffff")
        self.info_label.pack()

    def resize_bg(self, event):
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

    def add_patient(self):
        AddPatientWindow(self)

    def view_patients(self):
        ViewPatientsWindow(self)



# ------------------- Add Patient Window ------------------------

class AddPatientWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Add Patient")
        self.geometry("400x300")
        self.parent = parent

        self.original_image = Image.open("patient_bg.png")
        self.bg_label = tk.Label(self)
        self.bg_label.place(relwidth=1, relheight=1)
        self.bind("<Configure>", self.resize_bg)

        # Use a Frame with transparent background to hold entries on top of bg image
        form_frame = tk.Frame(self, bg="#ffffff")
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(form_frame, text="Name:", bg="#ffffff",font=("Times New Roman", 18)).pack(pady=10)
        self.name_entry = tk.Entry(form_frame,font=("Times New Roman", 16), width=30)
        self.name_entry.pack()

        tk.Label(form_frame, text="Age:", bg="#ffffff",font=("Times New Roman", 18)).pack(pady=10)
        self.age_entry = tk.Entry(form_frame,font=("Times New Roman", 18), width=30)
        self.age_entry.pack()

        tk.Label(form_frame, text="Illness:", bg="#ffffff",font=("Times New Roman", 18)).pack(pady=10)
        self.illness_entry = tk.Entry(form_frame,font=("Times New Roman", 18), width=30)
        self.illness_entry.pack()

        tk.Button(form_frame, text="Add",bg="#007BFF", fg="white", 
          font=("Times New Roman", 24), command=self.add_patient).pack(pady=10)

    def resize_bg(self, event):
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

    def add_patient(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        illness = self.illness_entry.get()

        if not name or not age or not illness:
            messagebox.showerror("Error", "All fields are required")
            return
        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Error", "Age must be a number")
            return

        self.parent.patients.append({"name": name, "age": age, "illness": illness})
        self.parent.info_label.config(text=f"Patient '{name}' added successfully!",font=("Times New Roman", 24, "bold"),)
        self.destroy()


# ------------------- View Patients Window ------------------------

class ViewPatientsWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("View Patients")
        self.geometry("500x400")
        self.parent = parent

        self.listbox = tk.Listbox(self, width=60)
        self.listbox.pack(pady=10)

        for idx, p in enumerate(self.parent.patients):
            self.listbox.insert(tk.END, f"{idx+1}. {p['name']} (Age: {p['age']}), Illness: {p['illness']}")

        tk.Button(self, text="Close", command=self.destroy).pack(pady=20)
        # ------------------- Doctor Management Page ------------------------



class DoctorManagementPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.doctors = [
            {"name": "Dr. Kamal Perera", "specialty": "Cardiologist"},
            {"name": "Dr. Nirmala Silva", "specialty": "Pediatrician"},
            {"name": "Dr. Anura Fernando", "specialty": "Surgeon"}
        ]

        # Background image
        self.original_image = Image.open("doctor_bg.jpg")
        self.bg_label = tk.Label(self)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.bind("<Configure>", self.resize_background)

        # Foreground content
        tk.Label(self, text="Doctor Management", font=("Times New Roman", 29), bg="#ec12ab").pack(pady=30)

        self.listbox = tk.Listbox(self, width=50, height=10, font=("Times New Roman", 14))
        self.listbox.pack(pady=20)

        for doctor in self.doctors:
            self.listbox.insert(tk.END, f"{doctor['name']} - {doctor['specialty']}")

        # Bind listbox selection event here
        self.listbox.bind('<<ListboxSelect>>', self.show_doctor_details)

        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardPage"),
                  font=("Times New Roman", 24), bg="#007BFF", fg="white").pack(pady=20)

    def resize_background(self, event):
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.configure(image=self.bg_image)
        self.bg_label.image = self.bg_image  # keep reference

    def show_doctor_details(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        index = selection[0]
        doctor = self.doctors[index]

        popup = tk.Toplevel(self)
        popup.title("Doctor Details")
        popup.geometry("350x250")

        tk.Label(popup, text=f"Name: {doctor['name']}", font=("Times New Roman", 14)).pack(pady=10)
        tk.Label(popup, text=f"Specialty: {doctor['specialty']}", font=("Times New Roman", 14)).pack(pady=10)

        # Arrival Time label and entry
        tk.Label(popup, text="Arrival Time:", font=("Times New Roman", 14)).pack(pady=(15, 5))
        arrival_time_entry = tk.Entry(popup, font=("Times New Roman", 14))
        arrival_time_entry.pack(pady=5)

        def save_details():
            arrival_time = arrival_time_entry.get().strip()
            if not arrival_time:
                messagebox.showwarning("Input Error", "Please enter arrival time.")
                return
            # Add appointment saving logic here if needed
            messagebox.showinfo("Success", "Successfully Saved")
            popup.destroy()



        tk.Button(popup, text="Save", font=("Times New Roman", 14), bg="#007BFF", fg="white", command=save_details).pack(pady=10)

        tk.Button(popup, text="Close",  font=("Times New Roman", 14), bg="#007BFF", fg="white",command=popup.destroy).pack(pady=10)
         # ------------------- DoctorsonDutyTodayPage------------------------
        # Doctors data and duty schedule (update as needed)
doctors = [
    {"id": 1, "name": "Dr. Perera", "specialization": "Cardiology"},
    {"id": 2, "name": "Dr. Silva", "specialization": "Neurology"},
    {"id": 3, "name": "Dr. Fernando", "specialization": "Pediatrics"},
]

duty_schedule = [
    {"doctor_id": 1, "duty_date": "2025-08-08"},
    {"doctor_id": 3, "duty_date": "2025-08-08"},
    {"doctor_id": 2, "duty_date": "2025-08-09"},
]

def get_doctors_on_duty_today():
    today = datetime.now().strftime('%Y-%m-%d')
    doctors_on_duty = []
    for duty in duty_schedule:
        if duty['duty_date'] == today:
            doctor = next((doc for doc in doctors if doc['id'] == duty['doctor_id']), None)
            if doctor:
                doctors_on_duty.append(doctor)
    return doctors_on_duty


class DoctorsonDutyTodayPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Background image (resize with window)
        self.original_image = Image.open("background.jpg")
        self.bg_label = tk.Label(self)
        self.bg_label.place(relwidth=1, relheight=1)
        self.bind("<Configure>", self.resize_bg)

        # Title label
        self.title_label = tk.Label(self, text="Doctors on Duty Today", font=("Times New Roman", 29), bg="#ec12ab")
        self.title_label.pack(pady=20)

        # Listbox to show doctors
        self.listbox = tk.Listbox(self, font=("Arial", 16), width=50)
        self.listbox.pack(pady=10)

        # Back button
        tk.Button(self, text="Back to Dashboard", bg="#007BFF", fg="white", 
          font=("Times New Roman", 24),
          command=lambda: controller.show_frame("DashboardPage")).pack(pady=20)
        self.populate_doctors()
         


    def resize_bg(self, event):
        resized = self.original_image.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

    def populate_doctors(self):
        self.listbox.delete(0, tk.END)
        doctors_today = get_doctors_on_duty_today()
        if doctors_today:
            for doc in doctors_today:
                self.listbox.insert(tk.END, f"{doc['name']} ({doc['specialization']})")
        else:
            self.listbox.insert(tk.END, "No doctors scheduled for today.")





# ------------------- Run App ------------------------

if __name__ == "__main__":
    app = HMSApp()
    app.mainloop()
