# from tkinter import *

# root = Tk()
# root.title("Calculator")
# root.geometry("300x400")

# entry = Entry(root, width=20, borderwidth=5, font=("Arial",18))
# entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# def click(num):
#     current = entry.get()
#     entry.delete(0, END)
#     entry.insert(0, str(current) + str(num))

# def clear():
#     entry.delete(0, END)

# def equal():
#     result = eval(entry.get())
#     entry.delete(0, END)
#     entry.insert(0, result)

# Button(root,text="1",padx=20,pady=20,command=lambda:click(1)).grid(row=1,column=0)
# Button(root,text="2",padx=20,pady=20,command=lambda:click(2)).grid(row=1,column=1)
# Button(root,text="3",padx=20,pady=20,command=lambda:click(3)).grid(row=1,column=2)
# Button(root,text="+",padx=20,pady=20,command=lambda:click("+")).grid(row=1,column=3)

# Button(root,text="4",padx=20,pady=20,command=lambda:click(4)).grid(row=2,column=0)
# Button(root,text="5",padx=20,pady=20,command=lambda:click(5)).grid(row=2,column=1)
# Button(root,text="6",padx=20,pady=20,command=lambda:click(6)).grid(row=2,column=2)
# Button(root,text="-",padx=20,pady=20,command=lambda:click("-")).grid(row=2,column=3)

# Button(root,text="7",padx=20,pady=20,command=lambda:click(7)).grid(row=3,column=0)
# Button(root,text="8",padx=20,pady=20,command=lambda:click(8)).grid(row=3,column=1)
# Button(root,text="9",padx=20,pady=20,command=lambda:click(9)).grid(row=3,column=2)
# Button(root,text="*",padx=20,pady=20,command=lambda:click("*")).grid(row=3,column=3)

# Button(root,text="C",padx=20,pady=20,command=clear).grid(row=4,column=0)
# Button(root,text="0",padx=20,pady=20,command=lambda:click(0)).grid(row=4,column=1)
# Button(root,text="=",padx=20,pady=20,command=equal).grid(row=4,column=2)
# Button(root,text="/",padx=20,pady=20,command=lambda:click("/")).grid(row=4,column=3)

# root.mainloop()

from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("360x420")
root.config(bg="green")

expression = ""

label = Label(root, text="0", bg="black", fg="white", anchor="e")
label.grid(row=0, column=0, columnspan=4, pady=(20,20), sticky="we")
label.config(font=("Verdana", 22, "bold"), padx=10, pady=10)

def press(num):
    global expression
    expression = expression + str(num)
    label.config(text=expression)

def equal():
    global expression
    result = str(eval(expression))
    label.config(text=result)
    expression = result

def clear():
    global expression
    expression = ""
    label.config(text="0")

Button(root,text="7",bg="orange",fg="white",width=5,height=2,command=lambda:press(7)).grid(row=1,column=0)
Button(root,text="8",bg="orange",fg="white",width=5,height=2,command=lambda:press(8)).grid(row=1,column=1)
Button(root,text="9",bg="orange",fg="white",width=5,height=2,command=lambda:press(9)).grid(row=1,column=2)
Button(root,text="/",bg="red",fg="white",width=5,height=2,command=lambda:press("/")).grid(row=1,column=3)

Button(root,text="4",bg="orange",fg="white",width=5,height=2,command=lambda:press(4)).grid(row=2,column=0)
Button(root,text="5",bg="orange",fg="white",width=5,height=2,command=lambda:press(5)).grid(row=2,column=1)
Button(root,text="6",bg="orange",fg="white",width=5,height=2,command=lambda:press(6)).grid(row=2,column=2)
Button(root,text="*",bg="red",fg="white",width=5,height=2,command=lambda:press("*")).grid(row=2,column=3)

Button(root,text="1",bg="orange",fg="white",width=5,height=2,command=lambda:press(1)).grid(row=3,column=0)
Button(root,text="2",bg="orange",fg="white",width=5,height=2,command=lambda:press(2)).grid(row=3,column=1)
Button(root,text="3",bg="orange",fg="white",width=5,height=2,command=lambda:press(3)).grid(row=3,column=2)
Button(root,text="-",bg="red",fg="white",width=5,height=2,command=lambda:press("-")).grid(row=3,column=3)

Button(root,text="C",bg="blue",fg="white",width=5,height=2,command=clear).grid(row=4,column=0)
Button(root,text="0",bg="orange",fg="white",width=5,height=2,command=lambda:press(0)).grid(row=4,column=1)
Button(root,text="=",bg="green",fg="white",width=5,height=2,command=equal).grid(row=4,column=2)
Button(root,text="+",bg="red",fg="white",width=5,height=2,command=lambda:press("+")).grid(row=4,column=3)

root.mainloop()