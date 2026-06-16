#!/usr/bin/env python3
from datetime import date
print("Today's date:", date.today())
print("Aaliyah Young")
# I state the code submitted is my own work.

import tkinter as tk
from tkinter import messagebox, scrolledtext #for GUI elements and pop-up messages

from grader_logic import StudentGrader

#initialize the StudentGrader with the CSV file containing student grades
grader = StudentGrader("student_grades.csv")
#list of valid commands that the user can execute
commands = [
    "average",
    "highest",
    "lowest",
    "pass",
    "fail",
    "all"
]

def run_command(event=None):
    #main function to process commands entered by the user
    #it also allows this function to be bound to buttons or pressing Enter

    #normalize command to lowercase and remove leading/trailing whitespace
    #makes commands work with any capitalization
    command = command_entry.get().strip().lower()

    result_text.config(state="normal")
    result_text.delete("1.0", tk.END)

    if command == "average":
        #display class average and passing grade
        result_text.insert(
            tk.END,
            f"Class Average: {grader.class_average()}\n"
        )

        result_text.insert(
            tk.END,
            f"Passing Grade: {round(grader.passing_grade,2)}\n"
        )

    elif command == "highest":
         #get the student with the highest average

        top_student = grader.highest_student()

        result_text.insert(
            tk.END,
            f"Highest Grade:\n"
            f"{top_student['Name']} "
            f"({round(top_student['Average'],2)})\n"
        )

    elif command == "lowest":
        #get the student with the lowest average
        low_student = grader.lowest_student()

        result_text.insert(
            tk.END,
            f"Lowest Grade:\n"
            f"{low_student['Name']} "
            f"({round(low_student['Average'],2)})\n"
        )

    elif command == "pass":
        #display all students who passed
        passing = grader.passing_students()

        for _, row in passing.iterrows():

            result_text.insert(
                tk.END,
                f"{row['Name']} - "
                f"{round(row['Average'],2)}\n"
            )

    elif command == "fail":
         #display all students who failed
        failing = grader.failing_students()

        for _, row in failing.iterrows():

            result_text.insert(
                tk.END,
                f"{row['Name']} - "
                f"{round(row['Average'],2)}\n"
            )

    elif command == "all":
         #display all students, their averages, and pass/fail status
        for _, row in grader.all_students().iterrows():

            result_text.insert(
                tk.END,
                f"{row['Name']} - "
                f"{round(row['Average'],2)} - "
                f"{row['Status']}\n"
            )

    else:
         #show an error popup if the command is invalid
        messagebox.showerror(
            "Error",
            "Invalid command"
        )
        #disable editing to prevent the user from modifying the results
    result_text.config(state="disabled")


def select_command(event):
    # Function triggered when a user selects a command from the Listbox
    # Updates the Entry widget with the selected command

    selection = command_listbox.curselection()

    if selection:
        #get the selected command and convert to lowercase
        cmd = command_listbox.get(selection[0]).lower()
         # Update the Entry widget with the selected command
        command_entry.delete(0, tk.END)
        command_entry.insert(0, cmd)

def clear_all():
    #function to reset the Entry and result display
    #useful for starting fresh without leftover data

    #clear command entry
    command_entry.delete(0, tk.END)

    #clear result text box
    result_text.config(state="normal")  #enable editing
    result_text.delete("1.0", tk.END)   #remove all previous results
    result_text.config(state="disabled")  #disable editing again


# -- GUI -- #

#create the main application window
root = tk.Tk()
#set window title
root.title("Student Grader Analyzer")
#set window size
root.geometry("390x380")

#logo
#for fun!
#im using try/except just incase if logo.png is missing
try:

    logo = tk.PhotoImage(
        file="logo.png" 
    ).subsample(4, 4) #reduce the image size by a factor of 4

    tk.Label(
        root,
        image=logo
    ).pack(pady=10) #add vertical spacing around logo

except Exception:
    #if logo isnt found, itll show a placeholder label
    tk.Label(
        root,
        text="[LOGO.PNG]"
    ).pack(pady=10)

#Command Entry Label
tk.Label(
    root,
    text="Command:"  #label to indicate where user types commands
).pack()

#Command Entry widget
command_entry = tk.Entry(
    root,
    width=40 #width in characters
)

command_entry.pack()
#bind the Enter key to run_command function
#allows user to press Enter instead of clicking the button
command_entry.bind(
    "<Return>",
    run_command
)

#Main Frame
main_frame = tk.Frame(root)
main_frame.pack(
    fill="both",  #fill entire width and height of parent
    pady=10,      #vertical padding
    padx=10       #horizontal padding
)

#menu frame (left side) containing command Listbox
menu_frame = tk.Frame(main_frame)
menu_frame.pack(
    side="left",  #align to the left of main_frame
    padx=10       #horizontal spacing
)

tk.Label(
    menu_frame,
    text="Command Menu:"  #explain what the Listbox is
).pack()

#listbox showing all available commands
command_listbox = tk.Listbox(
    menu_frame,
    height=len(commands)  #set height to fit all commands
)

#populate the Listbox with commands
for cmd in commands:
    command_listbox.insert(
        tk.END,
        cmd.title()  #display with first letter capitalized
    )
command_listbox.pack()

#bind Listbox selection to update Entry widget
command_listbox.bind(
    "<<ListboxSelect>>",
    select_command
)

#result frame (right side) to display outputs
result_frame = tk.Frame(main_frame)
result_frame.pack(
    side="left",  #align to the right of menu_frame
    padx=10
)

tk.Label(
    result_frame,
    text="Result:"  #label above the results box
).pack()

#scrolledText widget to display results with a scrollbar
result_text = scrolledtext.ScrolledText(
    result_frame,
    wrap=tk.WORD,       #wrap long lines at word boundaries
    state="disabled",   #start as read-only
    height=8            #height in lines
)
result_text.pack()

#frame for buttons at the bottom
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

#run Command button
tk.Button(
    button_frame,
    text="Run Command",
    width=15,
    command=run_command  #calls function to process command
).pack(side="left", padx=5)

#clear button to reset Entry and Results
tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_all
).pack(side="left", padx=5)

#exit button to close the application
tk.Button(
    button_frame,
    text="Exit",
    width=15,
    command=root.destroy  #closes the Tkinter window
).pack(side="left", padx=5)

#start the Tkinter main event loop
#keeps the window open and responsive
root.mainloop()
