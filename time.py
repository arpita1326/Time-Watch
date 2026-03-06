
import tkinter as tk
from time import strftime, localtime

root = tk.Tk()
root.title("Smart Digital Clock")
root.geometry("800x400")

is_dark_mode = False

def time():
    current_time = localtime()
    hour = current_time.tm_hour

    string = strftime('%I:%M:%S %p\n%A, %D')
    label.config(text=string)

    # Change colors based on time of day
    if not is_dark_mode:
        if 6 <= hour < 12:       # Morning
            label.config(bg="#FFF3B0", fg="black")
            root.config(bg="#FFF3B0")
        elif 12 <= hour < 18:    # Afternoon
            label.config(bg="#BEE7E8", fg="black")
            root.config(bg="#BEE7E8")
        else:                   # Night
            label.config(bg="#2C2F33", fg="white")
            root.config(bg="#2C2F33")

    label.after(1000, time)


def toggle_dark_mode():
    global is_dark_mode
    is_dark_mode = not is_dark_mode

    if is_dark_mode:
        label.config(bg="black", fg="white")
        root.config(bg="black")
        toggle_btn.config(text="☀ Light Mode")
    else:
        toggle_btn.config(text="🌙 Dark Mode")
        time()   # refresh colors


label = tk.Label(
    root,
    font=('calibri', 40, 'bold'),
    background='yellow',
    foreground='black',
    justify="center"
)
label.pack(pady=20)

toggle_btn = tk.Button(
    root,
    text="🌙 Dark Mode",
    font=("calibri", 14, "bold"),
    command=toggle_dark_mode
)
toggle_btn.pack()

time()
root.mainloop()
