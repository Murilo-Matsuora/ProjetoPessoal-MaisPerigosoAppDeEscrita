from tkinter import Tk, Label, Text, END, Button

TIME_BEFORE_RESET_IN_DS = 50
TITLE_FONT = ("Arial", 24, "bold")
INPUT_TEXT_FONT = ("Verdana", 16)

window = Tk()
window.title("Typing Torture")

def restart():
    global game_over, has_started_typing, score
    reset_btn.grid_forget()
    title_lbl.config(text="Start typing when ready")
    timer_lbl.config(text=f"{TIME_BEFORE_RESET_IN_DS / 10}")
    text_input.config(state="normal")
    text_input.focus_set()
    game_over = False
    has_started_typing = False
    score = TIME_BEFORE_RESET_IN_DS

def start_game_over_sequence():
    global game_over
    game_over = True
    title_lbl.config(text="Time's up!")
    text_input.delete("1.0", END)
    text_input.config(state="disabled")
    reset_btn.grid(row=1, column=0)

def countdown():
    global score, timer_id
    score -= 1
    timer_lbl.configure(text=f"{score / 10}")
    
    if score > 0:
        timer_id = window.after(100, countdown)
    else:
        start_game_over_sequence()
     


def on_key_press(event):
    global score, has_started_typing
    if game_over:
        return
    
    if event.char.isalnum() or event.keysym == 'space':
        score = TIME_BEFORE_RESET_IN_DS
        if not has_started_typing:
            has_started_typing = True
            title_lbl.config(text="Don't let the timer hit zero!")
            countdown()

title_lbl = Label(window, text="Start typing when ready", font=TITLE_FONT)
title_lbl.grid(row=0, column=0)

timer_lbl = Label(window, text=f"{TIME_BEFORE_RESET_IN_DS / 10}")
timer_lbl.grid(row=2, column=0)

text_input = Text(window, font=INPUT_TEXT_FONT)
text_input.grid(row=1, column=0)
text_input.focus_set()

reset_btn = Button(window, text="Restart", command=restart)
reset_btn.grid_forget()

has_started_typing = False
game_over = False
score = TIME_BEFORE_RESET_IN_DS
timer_id = None

window.bind("<Key>", on_key_press)

window.mainloop()