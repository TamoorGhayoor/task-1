# Simple Alarm Clock using Tkinter
# This code is beginner-friendly and well-commented for easy explanation.
import tkinter as tk
from tkinter import messagebox
import time
import threading

# Function to update the current time label every second
def update_time():
	current_time = time.strftime('%H:%M:%S')
	time_label.config(text="Current Time: " + current_time)
	# Call this function again after 1000ms (1 second)
	root.after(1000, update_time)

# Function to check the alarm in a separate thread
def check_alarm():
	while True:
		alarm_time = f"{hour_var.get().zfill(2)}:{minute_var.get().zfill(2)}"
		now = time.strftime('%H:%M')
		if alarm_time == now:
			# Show a message box when alarm time is reached
			messagebox.showinfo("Alarm", f"It's {alarm_time}! Time's up!")
			break
		time.sleep(1)

# Function to start the alarm thread
def set_alarm():
	# Start a new thread so the GUI doesn't freeze
	t = threading.Thread(target=check_alarm)
	t.daemon = True
	t.start()

# Create the main window
root = tk.Tk()
root.title("Simple Alarm Clock")
root.geometry("300x200")
root.resizable(False, False)

# Variables to store hour and minute
hour_var = tk.StringVar()
minute_var = tk.StringVar()

# Label to display current time
time_label = tk.Label(root, text="Current Time: ", font=("Arial", 14))
time_label.pack(pady=10)

# Frame for alarm input
frame = tk.Frame(root)
frame.pack(pady=10)

# Hour entry
tk.Label(frame, text="Hour (24h):").grid(row=0, column=0)
hour_entry = tk.Entry(frame, textvariable=hour_var, width=5)
hour_entry.grid(row=0, column=1)

# Minute entry
tk.Label(frame, text="Minute:").grid(row=0, column=2)
minute_entry = tk.Entry(frame, textvariable=minute_var, width=5)
minute_entry.grid(row=0, column=3)

# Set Alarm button
set_button = tk.Button(root, text="Set Alarm", command=set_alarm)
set_button.pack(pady=10)

# Start updating the current time
update_time()

# Start the GUI event loop
root.mainloop()
