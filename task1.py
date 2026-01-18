import tkinter as tk
from tkinter import messagebox
import turtle
import colorsys

# Setup the Main Window
window = tk.Tk()
window.title("L-System Generator")
window.geometry("1000x600")
window.configure(bg="white")

# Create frames
left_frame = tk.Frame(window, width=250, bg="lightgray")
left_frame.pack(side="left", fill="y")

right_frame = tk.Frame(window, bg="white")
right_frame.pack(side="right", fill="both", expand=True)

# Create canvas
canvas = tk.Canvas(right_frame, bg="black")
canvas.pack(fill="both", expand=True)

# Setup Turtle
screen = turtle.TurtleScreen(canvas)
screen.bgcolor("black")
t = turtle.RawTurtle(screen)
t.hideturtle()
t.speed(0)

#Create Inputs 

tk.Label(left_frame, text="Fractal Controls", bg="lightgray", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(left_frame, text="Axiom:", bg="lightgray").pack(anchor="w", padx=10)
axiom_entry = tk.Entry(left_frame)
axiom_entry.insert(0, "X")
axiom_entry.pack(fill="x", padx=10)

tk.Label(left_frame, text="Rules (one per line):", bg="lightgray").pack(anchor="w", padx=10, pady=(10,0))
rules_box = tk.Text(left_frame, height=4, width=20)
rules_box.insert("1.0", "X:F+[[X]-X]-F[-FX]+X\nF:FF")
rules_box.pack(fill="x", padx=10)

tk.Label(left_frame, text="Angle:", bg="lightgray").pack(anchor="w", padx=10, pady=(10,0))
angle_entry = tk.Entry(left_frame)
angle_entry.insert(0, "25")
angle_entry.pack(fill="x", padx=10)

tk.Label(left_frame, text="Iterations:", bg="lightgray").pack(anchor="w", padx=10, pady=(10,0))
iter_entry = tk.Entry(left_frame)
iter_entry.insert(0, "5")
iter_entry.pack(fill="x", padx=10)

tk.Label(left_frame, text="Step Distance:", bg="lightgray").pack(anchor="w", padx=10, pady=(10,0))
dist_entry = tk.Entry(left_frame)
dist_entry.insert(0, "5")
dist_entry.pack(fill="x", padx=10)

#Logic Functions

def expand_string(axiom, rules, steps):
    current_string = axiom
    for i in range(steps):
        new_string = ""
        for char in current_string:
            if char in rules:
                new_string += rules[char]
            else:
                new_string += char
        current_string = new_string
    return current_string

def draw_fractal():
    try:
        axiom = axiom_entry.get()
        rules_text = rules_box.get("1.0", "end").strip().split("\n")
        angle = float(angle_entry.get())
        iterations = int(iter_entry.get())
        dist = float(dist_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please check your numbers.")
        return

    if iterations > 7:
        confirm = messagebox.askyesno("Warning", "High iterations might freeze the app. Continue?")
        if not confirm:
            return

    rules = {}
    for line in rules_text:
        parts = line.split(":")
        if len(parts) == 2:
            rules[parts[0].strip()] = parts[1].strip()

    final_string = expand_string(axiom, rules, iterations)

    # Drawing
    screen.tracer(0, 0)
    t.reset()
    t.hideturtle()
    t.penup()
    t.goto(0, -200)
    t.setheading(90)
    t.pendown()
    
    stack = []
    length = len(final_string)
    
    for i in range(length):
        char = final_string[i]
        
        # Gradient
        color_ratio = i / length
        rgb = colorsys.hsv_to_rgb(color_ratio, 1.0, 1.0)
        t.pencolor(rgb)

        if char == 'F':
            t.forward(dist)
        elif char == '+':
            t.right(angle)
        elif char == '-':
            t.left(angle)
        elif char == '[':
            stack.append((t.pos(), t.heading()))
        elif char == ']':
            if stack:
                pos, heading = stack.pop()
                t.penup()
                t.goto(pos)
                t.setheading(heading)
                t.pendown()

    screen.update()


# button defined
btn = tk.Button(left_frame, text="Generate", bg="darkblue", fg="white", command=draw_fractal)
btn.pack(fill="x", padx=10, pady=20)

# Start
window.mainloop()