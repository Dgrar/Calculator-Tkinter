from tkinter import *
from math import floor

opperation = ""

def add_to_operation(val):
	global opperation
	opperation += str(val)
	update_text(opperation)


def update_text(text):
	text_win.delete(0,"end")
	text_win.insert("end", text)

def clear_all():
    global opperation
    opperation = ""
    text_win.delete(0,"end")

def remove_1_from_opp():
    global opperation
    opperation = opperation[:-1]
    update_text(opperation)

def operate():
    global opperation
    try:
        result = eval(text_win.get())
        if result == floor(result):
            result = floor(result)
        update_text(result)
        opperation = str(result)
    except: 
        print("Error")



pad_x_val = 15
pad_y_val = 15

root = Tk()

root.title("Calculator")
root.geometry("750x700")
root.resizable(width=0,height=0)
root.config(bg="Gray")

lbl = Label(root, text="Calculator", font=("Times New Roman",20), bg="Blue", fg="Red",height=2)
lbl.pack(fill=X)

text_win = Entry(root, state="normal",font=("Times New Roman", 20, "bold"))
text_win.pack(expand=TRUE,fill="both",padx=10)

frame = Frame(root, bg="grey")
frame.pack(fill="both",expand=TRUE)

btn_1 = Button(frame, text="1", command=lambda: add_to_operation(1), width=9,height=3)
btn_1.grid(column=0,row=0,padx=pad_x_val,pady=pad_y_val)

btn_2 = Button(frame, text="2", command=lambda: add_to_operation(2), width=9,height=3)
btn_2.grid(column=1,row=0,padx=pad_x_val,pady=pad_y_val)

btn_3 = Button(frame, text="3", command=lambda: add_to_operation(3), width=9,height=3)
btn_3.grid(column=2,row=0,padx=pad_x_val,pady=pad_y_val)

btn_add = Button(frame, text="+", command=lambda: add_to_operation("+"), width=9,height=3)
btn_add.grid(column=3,row=0,padx=pad_x_val,pady=pad_y_val)

btn_4 = Button(frame, text="4", command=lambda: add_to_operation(4), width=9,height=3)
btn_4.grid(column=0,row=1,padx=pad_x_val,pady=pad_y_val)

btn_5 = Button(frame, text="5", command=lambda: add_to_operation(5), width=9,height=3)
btn_5.grid(column=1,row=1,padx=pad_x_val,pady=pad_y_val)

btn_6 = Button(frame, text="6", command=lambda: add_to_operation(6), width=9,height=3)
btn_6.grid(column=2,row=1,padx=pad_x_val,pady=pad_y_val)

btn_remove = Button(frame, text="-", command=lambda: add_to_operation("-"), width=9,height=3)
btn_remove.grid(column=3,row=1,padx=pad_x_val,pady=pad_y_val)

btn_7 = Button(frame, text="7", command=lambda: add_to_operation(7), width=9,height=3)
btn_7.grid(column=0,row=2,padx=pad_x_val,pady=pad_y_val)

btn_8 = Button(frame, text="8", command=lambda: add_to_operation(8), width=9,height=3)
btn_8.grid(column=1,row=2,padx=pad_x_val,pady=pad_y_val)

btn_9 = Button(frame, text="9", command=lambda: add_to_operation(9), width=9,height=3)
btn_9.grid(column=2,row=2,padx=pad_x_val,pady=pad_y_val)

btn_mul = Button(frame, text="X", command=lambda: add_to_operation("*"), width=9,height=3)
btn_mul.grid(column=3,row=2,padx=pad_x_val,pady=pad_y_val)

btn_0 = Button(frame, text="0", command=lambda: add_to_operation(0), width=9,height=3)
btn_0.grid(column=1,row=3,padx=pad_x_val,pady=pad_y_val)

btn_div = Button(frame, text="/", command=lambda: add_to_operation("/"), width=9,height=3)
btn_div.grid(column=2,row=3,padx=pad_x_val,pady=pad_y_val)

btn_clear = Button(frame, text="Clear", command=clear_all, width=9,height=3)
btn_clear.grid(column=0,row=3,padx=pad_x_val,pady=pad_y_val)

btn_res = Button(frame, text="=", command=operate, width=6,height=2, font=("Arial", 30))
btn_res.grid(column=4,row=3,padx=pad_x_val,pady=pad_y_val)

btn_pow = Button(frame, text="^", command=lambda: add_to_operation("**"), width=9,height=3)
btn_pow.grid(column=4,row=0,padx=pad_x_val,pady=pad_y_val)

btn_par_open = Button(frame, text="(", command=lambda: add_to_operation("("), width=9,height=3)
btn_par_open.grid(column=4,row=1,padx=pad_x_val,pady=pad_y_val)

btn_par_close = Button(frame, text=")", command=lambda: add_to_operation(")"), width=9,height=3)
btn_par_close.grid(column=4,row=2,padx=pad_x_val,pady=pad_y_val)

btn_supr = Button(frame, text="Supr", command=remove_1_from_opp, width=9,height=3)
btn_supr.grid(column=3,row=3,padx=pad_x_val,pady=pad_y_val)

root.bind("<Return>", lambda event: operate())
root.bind("<KP_Enter>", lambda event: operate())

root.mainloop()