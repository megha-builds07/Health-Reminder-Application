import speech_recognition as sr
import tkinter as tk
from tkinter import messagebox
import datetime
import threading
import time
import pyttsx3
current_user = ""
import json

def load_users():
    try:
        with open("users.json", "r") as f:
            return json.load(f)
    except:
        return {}
def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f)

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()
def show_signup():
    clear_screen()
    users = load_users()

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Sign Up",
             font=("Arial", 20, "bold"),
             bg="#1e1e2f", fg="#00ffd5").pack(pady=20)

    tk.Label(frame, text="Username", bg="#1e1e2f", fg="white").pack()
    entry_user = tk.Entry(frame)
    entry_user.pack(pady=5)

    tk.Label(frame, text="Password", bg="#1e1e2f", fg="white").pack()
    entry_pass = tk.Entry(frame, show="*")
    entry_pass.pack(pady=5)

    def register():
        username = entry_user.get()
        password = entry_pass.get()

        if username == "" or password == "":
            messagebox.showwarning("Error", "Fill all fields")
            return

        if username in users:
            messagebox.showerror("Error", "User already exists")
        else:
            users[username] = password
            save_users(users)
            messagebox.showinfo("Success", "Account created")
            show_login()

    tk.Button(frame, text="Sign Up",
              bg="#00c9a7", command=register).pack(pady=10)

    tk.Button(frame, text="Already have account? Login",
              command=show_login).pack()
def show_login():
    clear_screen()
    users = load_users()

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Login",
             font=("Arial", 20, "bold"),
             bg="#1e1e2f", fg="#00ffd5").pack(pady=20)

    tk.Label(frame, text="Username", bg="#1e1e2f", fg="white").pack()
    entry_user = tk.Entry(frame)
    entry_user.pack(pady=5)

    tk.Label(frame, text="Password", bg="#1e1e2f", fg="white").pack()
    entry_pass = tk.Entry(frame, show="*")
    entry_pass.pack(pady=5)

    def login():
        username = entry_user.get()
        password = entry_pass.get()

        if username in users and users[username] == password:
            global current_user
            current_user = username
            show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid login")

    tk.Button(frame, text="Login",
              bg="#00c9a7", command=login).pack(pady=10)

    tk.Button(frame, text="Create new account",
              command=show_signup).pack()
engine = pyttsx3.init()
engine.setProperty('rate', 150)   # speed of voice
engine.setProperty('volume', 1)   # volume (max = 1)
def speak(text):
    engine.say(text)
    engine.runAndWait()

reminders = []
root = tk.Tk()
root.title("Accessible Health Reminder")
root.geometry("500x550")
root.configure(bg="#1e1e2f")  # dark modern theme

def show_history():
    clear_screen()

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    tk.Label(
        frame,
        text="Reminder History",
        font=("Arial", 18, "bold"),
        bg="#1e1e2f",
        fg="white"
    ).pack(pady=20)

    history_list = tk.Listbox(
        frame,
        width=50,
        height=15,
        font=("Arial", font_size)
    )
    history_list.pack(pady=10)

    for r in reminders:
        if r["status"] == "Taken":
            history_list.insert(
                tk.END,
                f"💊 {r['task']} at {r['time']} - Completed"
            )

    tk.Button(
        frame,
        text="Back to Dashboard",
        command=show_dashboard
    ).pack(pady=10)
def save_reminders():
    with open(f"{current_user}_reminders.json", "w") as f:
        json.dump(reminders, f)


def load_reminders():
    global reminders
    try:
        with open(f"{current_user}_reminders.json", "r") as f:
            reminders = json.load(f)
    except:
        reminders = []
def check_reminders():
    while True:
        now = datetime.datetime.now().strftime("%H:%M")

        for r in reminders:
            if r["time"] == now and r["status"] == "Pending":
                root.after(
                    0,
                    lambda task=r["task"]: messagebox.showinfo("Reminder", task)
                )
                speak(f"Time to take {r['task']}")
                reminders[reminders.index(r)]["status"] = "Alerted"
                save_reminders()
        time.sleep(10)
def get_stats():
    total = len(reminders)
    taken = sum(1 for r in reminders if r["status"] == "Taken")
    pending = total - taken
    return total, taken, pending
def show_report():
    clear_screen()

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    total = len(reminders)
    taken = sum(1 for r in reminders if r["status"] == "Taken")
    pending = total - taken

    if total > 0:
        percentage = (taken / total) * 100
    else:
        percentage = 0

    tk.Label(
        frame,
        text="Weekly Report",
        font=("Arial", 20, "bold"),
        bg="#1e1e2f",
        fg="white"
    ).pack(pady=20)

    tk.Label(
        frame,
        text=f"Total Reminders: {total}",
        font=("Arial", 14),
        bg="#1e1e2f",
        fg="white"
    ).pack(pady=10)

    tk.Label(
        frame,
        text=f"Completed: {taken}",
        font=("Arial", 14),
        bg="#1e1e2f",
        fg="green"
    ).pack(pady=10)

    tk.Label(
        frame,
        text=f"Pending: {pending}",
        font=("Arial", 14),
        bg="#1e1e2f",
        fg="orange"
    ).pack(pady=10)

    tk.Label(
        frame,
        text=f"Completion Rate: {percentage:.2f}%",
        font=("Arial", 14, "bold"),
        bg="#1e1e2f",
        fg="#00ffd5"
    ).pack(pady=20)

    tk.Button(
        frame,
        text="Back",
        command=show_dashboard
    ).pack(pady=10)
font_size = 12
high_contrast = False
def increase_font():
    global font_size
    font_size += 2

    def toggle_contrast():
        global high_contrast

        if high_contrast:
            root.configure(bg="#e6f2ff")
            high_contrast = False
        else:
            root.configure(bg="black")
            high_contrast = True
            high_contrast = False
def show_settings():
    clear_screen()

    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    tk.Label(
        frame,
        text="Settings",
        font=("Arial", 20, "bold"),
        bg="#1e1e2f",
        fg="white"
    ).pack(pady=20)

    tk.Button(
        frame,
        text="Increase Font Size",
        width=20,
        command=increase_font
    ).pack(pady=10)

    tk.Button(
        frame,
        text="High Contrast Mode",
        width=20,
        command=toggle_contrast
    ).pack(pady=10)

    tk.Button(
        frame,
        text="Voice Speed +",
        width=20,
        command=lambda: engine.setProperty(
            'rate',
            engine.getProperty('rate') + 25
        )
    ).pack(pady=10)

    tk.Button(
        frame,
        text="Back",
        command=show_dashboard
        ).pack(pady=20)
    high_contrast = False
def take_voice_input(entry_task):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        messagebox.showinfo("Voice Input", "Speak now...")

        try:
            audio = recognizer.listen(source, timeout=5)

            text = recognizer.recognize_google(audio)

            entry_task.delete(0, tk.END)
            entry_task.insert(0, text)

            messagebox.showinfo("Success", f"You said: {text}")

        except sr.UnknownValueError:
            messagebox.showwarning("Error", "Could not understand voice")

        except sr.RequestError:
            messagebox.showwarning("Error", "Internet required for voice recognition")

        except Exception as e:
            messagebox.showwarning("Error", str(e))

def take_voice_time(entry_box):
    import speech_recognition as sr

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        speak("Tell reminder time")
        audio = recognizer.listen(source)

    try:
        time_text = recognizer.recognize_google(audio)
        print("Time:", time_text)

        # convert spoken words to time format
        time_text = time_text.lower()

        time_text = time_text.replace(":", "")
        time_text = time_text.replace(" ", "")

        entry_box.delete(0, tk.END)
        entry_box.insert(0, time_text)

    except:
        speak("Sorry, I could not understand time")


def toggle_contrast():
    global high_contrast

    if high_contrast:
        root.configure(bg="#e6f2ff")
        high_contrast = False
    else:
        root.configure(bg="black")
        high_contrast = True
def show_dashboard():
    clear_screen()
    load_reminders()
    frame = tk.Frame(root, bg="#1e1e2f")
    frame.pack(fill="both", expand=True)

    # Title
    tk.Label(frame, text="Health Reminder App",
             font=("Helvetica", 18, "bold"),
             bg="#1e1e2f", fg="#00ffd5").pack(pady=15)
    tk.Label(frame,
             text=f"Welcome, {current_user}",
             font=("Arial", 12),
             bg="#1e1e2f",
             fg="white").pack(pady=5)
    nav_frame = tk.Frame(frame, bg="#1e1e2f")
    nav_frame.pack(pady=10)

    total, taken, pending = get_stats()
    nav_frame = tk.Frame(frame, bg="#1e1e2f")
    nav_frame.pack(pady=10)
    stats_text = f"Total: {total} | Taken: {taken} | Pending: {pending}"

    tk.Label(frame,
             text=stats_text,
             font=("Arial", 12, "bold"),
             bg="#1e1e2f",
             fg="#00ffd5").pack(pady=5)

    input_frame = tk.Frame(frame, bg="white", bd=2, relief="ridge")
    input_frame.pack(pady=10, padx=20, fill="x")

    # Task input
    tk.Label(input_frame, text="Enter Task:",
             font=("Arial", 12), bg="white").pack(pady=5)

    entry_task = tk.Entry(input_frame, font=("Arial", 12), width=30)
    entry_task.pack(pady=5)

    # Time input
    tk.Label(input_frame, text="Set Time (HH:MM):",
             font=("Arial", 12), bg="white").pack(pady=5)
    entry_time = tk.Entry(input_frame, font=("Arial", 12), width=30)
    entry_time.pack(pady=5)
    def add_reminder():
        task = entry_task.get()
        time = entry_time.get()

        if task == "" or time == "":
            messagebox.showwarning("Warning", "Enter task and time")
            return

        try:
            time = datetime.datetime.strptime(time, "%H:%M").strftime("%H:%M")
        except ValueError:
            messagebox.showwarning("Warning", "Enter time in HH:MM format")
            return

        reminder = {
            "task": task,
            "time": time,
            "status": "Pending"
        }

        reminders.append(reminder)
        save_reminders()
        listbox.insert(tk.END, f"{task} at {time} - Pending")

        entry_task.delete(0, tk.END)
        entry_time.delete(0, tk.END)
    def mark_taken():
        selected = listbox.curselection()

        if selected:
            index = selected[0]
            reminders[index]["status"] = "Taken"
            save_reminders()
            listbox.delete(index)
            r = reminders[index]
            listbox.insert(index, f"{r['task']} at {r['time']} - Taken")

    def snooze():
        selected = listbox.curselection()

        if selected:
            index = selected[0]

            import datetime

            old_time = reminders[index]["time"]
            time_obj = datetime.datetime.strptime(old_time, "%H:%M")

            new_time = (time_obj + datetime.timedelta(minutes=5)).strftime("%H:%M")

            reminders[index]["time"] = new_time
            save_reminders()
            listbox.delete(index)
            r = reminders[index]
            listbox.insert(index, f"💊 {r['task'].capitalize()} at {r['time']} - {r['status']}")

    def delete_reminder():
        selected = listbox.curselection()

        if selected:
            index = selected[0]

            reminders.pop(index)
            save_reminders()
            listbox.delete(index)
        else:
            messagebox.showwarning("Warning", "Select a reminder to delete")

    def search_reminder():
        keyword = entry_task.get().lower()

        listbox.delete(0, tk.END)

        found = False

        for r in reminders:
            if keyword in r["task"].lower():
                listbox.insert(
                    tk.END,
                    f"💊 {r['task']} at {r['time']} - {r['status']}"
                )
                found = True

        if not found:
            messagebox.showinfo("Search", "No matching reminder found")

    # Button
    btn_add = tk.Button(input_frame, text="Add Reminder",
                        font=("Arial", 12, "bold"),
                        bg="#007acc", fg="white",
                        width=20,
                        command=add_reminder)
    btn_add.pack(pady=15)
    btn_taken = tk.Button(input_frame, text="Mark as Taken",
                           bg="green", fg="white",
                           width=20,
                           command=mark_taken)
    btn_taken.pack(pady=5)
    btn_snooze = tk.Button(input_frame, text="Snooze (5 min)",
                            bg="orange", fg="white",
                            width=20,
                            command=snooze)
    btn_snooze.pack(pady=5)
    btn_delete = tk.Button(
        input_frame,
        text="Delete Reminder",
        bg="red",
        fg="white",
        width=20,
        command=delete_reminder
    )
    btn_delete.pack(pady=5)

    btn_history = tk.Button(
        input_frame,
        text="View History",
        bg="purple",
        fg="white",
        width=20,
        command=show_history
    )
    btn_history.pack(pady=5)

    btn_search = tk.Button(
        input_frame,
        text="Search Reminder",
        bg="purple",
        fg="white",
        width=20,
        command=search_reminder
    )
    btn_search.pack(pady=5)

    tk.Button(
        nav_frame,
        text="Dashboard",
        width=12,
        command=show_dashboard
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        nav_frame,
        text="History",
        width=12,
        command=show_history
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        nav_frame,
        text="Logout",
        width=12,
        bg="red",
        fg="white",
        command=show_login
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        nav_frame,
        text="Report",
        width=12,
        command=show_report
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        nav_frame,
        text="Settings",
        width=12,
        command=show_settings
    ).grid(row=0, column=4, padx=5)

    btn_voice = tk.Button(
        input_frame,
        text="🎤 Speak Task",
        bg="blue",
        fg="white",
        width=20,
        command=lambda: take_voice_input(entry_task)
    )
    btn_voice.pack(pady=5)

    btn_voice_time = tk.Button(
        input_frame,
        text="🎤 Speak Time",
        bg="purple",
        fg="white",
        width=20,
        command=lambda: take_voice_time(entry_time)
    )
    btn_voice_time.pack(pady=5)

    # Reminder list
    listbox = tk.Listbox(input_frame, font=("Arial", 12),
                         width=40, height=8)
    for r in reminders:
        listbox.insert(
            tk.END,
            f"💊 {r['task'].capitalize()} at {r['time']} - {r['status']}"
        )
    # Buttons frame
    btn_frame = tk.Frame(frame, bg="#e6f2ff")
    btn_frame.pack(pady=10)

    btn_font = tk.Button(btn_frame, text="Increase Font",
                         bg="#4CAF50", fg="white", width=15)
    btn_font.grid(row=0, column=0, padx=10)

    btn_contrast = tk.Button(btn_frame, text="High Contrast",
                             bg="#333", fg="white", width=15)
    btn_contrast.grid(row=0, column=1, padx=10)
    listbox.pack(pady=10)
thread = threading.Thread(target=check_reminders, daemon=True)
thread.start()
show_signup()
root.mainloop()
