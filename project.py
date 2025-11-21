import tkinter as tk
from plyer import notification
from tkinter import messagebox
from PIL import Image, ImageTk
import time
import pyttsx3 as x
t = tk.Tk()
t.title('Notifier')
t.geometry("500x300")
img = Image.open("notify-label.png")
tkimage = ImageTk.PhotoImage(img)

# get details
def get_details():
    get_title = title.get()
    get_msg = msg.get()
    get_time = time_entry.get()  # Retrieve entered time
   
    if get_title == "" or get_msg == "" or get_time == "":
        messagebox.showerror("Alert", "All fields are required!")
    else:
        try:
            hours, minutes = map(int, get_time.split(':'))
            # Calculate time difference in seconds
            current_time = time.localtime()
            target_time = time.mktime(current_time[:3] + (hours, minutes, 0) + current_time[6:])
            time_diff = max(target_time - time.time(), 0)
            # Schedule notification
            messagebox.showinfo("Notifier set", "Notification set!")
            t.after(int(time_diff * 1000), lambda: show_notification(get_title, get_msg))
        except ValueError:
            messagebox.showerror("Alert", "Invalid time format! Please use HH:MM format.")

def show_notification(title_, message):
    notification.notify(
        title=title_,
        message=message,
        app_name="Notifier",
        app_icon=None,
        toast=True,
        timeout=10
    )
    s=x.init()
    s.say(message)
    s.runAndWait()

img_label = tk.Label(t, image=tkimage).grid()

# Label - Title
t_label = tk.Label(t, text="Title to Notify", font=("poppins", 10))
t_label.place(x=12, y=70)

# ENTRY - Title
title = tk.Entry(t, width="25", font=("poppins", 13))
title.place(x=123, y=70)

# Label - Message
m_label = tk.Label(t, text="Display Message", font=("poppins", 10))
m_label.place(x=12, y=120)

# ENTRY - Message
msg = tk.Entry(t, width="40", font=("poppins", 13))
msg.place(x=123,height=30, y=120)

# Label - Time
time_label = tk.Label(t, text="Set Time (HH:MM)", font=("poppins", 10))
time_label.place(x=12, y=175)

# ENTRY - Time
time_entry = tk.Entry(t, width="8", font=("poppins", 13))
time_entry.place(x=160, y=175)

# Button
but = tk.Button(t, text="SET NOTIFICATION", font=("poppins", 10, "bold"), fg="#ffffff", bg="#528DFF", width=20,
                 relief="raised", command=get_details)
but.place(x=170, y=230)

t.resizable(0, 0)
t.mainloop()