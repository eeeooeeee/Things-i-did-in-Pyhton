import tkinter as tk
import random
import time
from playsound3 import playsound
time_left = 30 * 60

def generate_equation():
    operators = [ '+', '-', '*', '/']
    num1 = random.randint(1, 100)
    num2 = random.randint(1, 100)
    operators = random.choice(operators)
    equation = f"({num1} {operators} {num2})"
    global current_answer
    current_answer = round(eval(equation), 2)
    return equation

def reset_timer():
    global time_left
    time_left = 30 * 60
    

def countdown():
    global time_left
    if time_left > 0:
        time_left -= 1

        minutes = time_left // 60
        seconds = time_left % 60

        timer_label.config(text=f"Time: {minutes}m {seconds}s")

        root.after(1000, countdown)
    else:
        print("you stupid, you take too long. Its:", current_answer)
        playsound("d:\\other shite\\modshit\\FAHHH.mp3")
        reset_timer()
        update_equation()

def update_equation():
    equation = generate_equation()
    equation_label.config(text=equation)

def check_answer():
    user_input = float(answer_entry.get())
    float(user_input)
    if user_input == current_answer:
        print("Correct! Now DIE")
        status_label.config(text="Correct! Now DIE", font=("Comic Sans MS", 14), fg="green")
        status_label.pack()
        playsound("d:\\other shite\\modshit\\Low Cortisol.mp3")
        reset_timer() 
        update_equation()
    else:
        print("WRONG, bitchazz. The correct answer is:", current_answer)
        status_label.config(text=f"WRONG, bitchazz. The correct answer is: {current_answer}", font=("Comic Sans MS", 14), fg="red")
        status_label.pack()
        playsound("d:\\other shite\\modshit\\FAHHH.mp3")


def load_window():
    global root
    global equation_label
    global status_label
    root = tk.Tk()
    root.attributes('-topmost', True)
    root.geometry("400x300")
    print("Ready your BUM up")
    status_label = tk.Label(root, text="", font=("Comic Sans MS", 14))
    status_label.pack()
    equation_label = tk.Label(root, text="", font=("Comic Sans MS", 24))
    equation_label.pack(pady=20)
    global answer_entry
    answer_entry = tk.Entry(root, font=("Comic sans MS", 14))
    answer_entry.pack(pady=10)
    submit_button = tk.Button(root, text="Submit", command=check_answer)
    submit_button.pack(pady=10)
    root.title("Random Equation Every Minute")
    update_equation()
    global timer_label
    timer_label = tk.Label(root, text="Time: 30m", font=("Comic Sans MS", 14))
    timer_label.pack(pady=10)
    root.mainloop()
load_window()
