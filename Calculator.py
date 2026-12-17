import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count=len(button_values) #5
column_count=len(button_values[0]) #4

# colors of the buttons 
color_LightGray="#D4D4D2"
color_Black= "#1C1C1C"
color_DarkGray="#505050"
color_Orange="#FF9500"
color_white="white"

window =tkinter.Tk() 
window.title("Calc")
window.resizable(False,False)



frame=tkinter.Frame(window)
label=tkinter.Label(frame, text="0", font=("Arial",30),background=color_Black,
                    foreground=color_white,anchor="e" ,width=column_count)



label.grid(row=0,column=0,columnspan=column_count,sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1,
                                  command=lambda value=value: button_click(value))
       
       
       
        if value in top_symbols:
            button.configure(background=color_LightGray, foreground=color_Black)
        elif value in right_symbols:
            button.configure(background=color_Orange, foreground=color_white)
        else: 
              button.configure(background=color_DarkGray, foreground=color_white)
            
            
        button.grid(row=row+1, column=column,)

frame.pack()


# make thge button works 

A="0"
operation=None
B=None
def clear():
    global A, B, operation
    A = "0"
    B = None
    operation = None
    label.configure(text="0")

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_click(value):
    global right_symbols, top_symbols, label, A, B, operation

    if value in top_symbols:
        if value == "AC":
            clear()
        elif value == "+/-":
            result = float(label["text"]) * -1
            label.configure(text=remove_zero_decimal(result))
        elif value == "%":
            result = float(label["text"]) / 100
            label.configure(text=remove_zero_decimal(result))



    elif value in right_symbols:
        if value == "=":
            if A is not None and operation is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)




                if operation == "+":
                   
                    label.configure(text=remove_zero_decimal(numA + numB))
                elif operation == "-":

                    label.configure(text=remove_zero_decimal(numA - numB))
                elif operation == "×":

                    label.configure(text=remove_zero_decimal(numA * numB))
                elif operation == "÷":

                    if numB != 0:
                        label.configure(text=remove_zero_decimal(numA / numB))
                    else:
                        label.configure(text="Error")

                A = "0"
                B = None
                operation = None

        elif value in "+-×÷":
            if operation is None:
                A = label["text"]
                label.configure(text="0")
                B = "0"
            operation = value

    else:
        if value == ".":
            if "." not in label["text"]:
                label.configure(text=label["text"] + value)
        elif value in "0123456789":
            if label["text"] == "0":
                label.configure(text=value)
            else:
                label.configure(text=label["text"] + value)

# place of the window on the screen
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

# the calulation of the window with x and y 
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.mainloop()