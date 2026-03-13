from tkinter import*

root=Tk()
root.title("calculator")
root.geometry("360x420")
root.config(bg="green")

label=Label(root, text="0",bg="black",fg="white")
label.grid(row=0,column=0,columnspan=0,pady=(30,25),sticky="w")
label.config(font=("verdana",19,"bold"))

button7=Button(root,text="7"(bg="#77DC45",fg="white",width=4,height=4))
button7.grid(row=1,column=0)
button7.config(font=("verdana",14))

button8=Button(root,text="8"(bg="#77DC45",fg="white",width=4,height=4))
button8.grid(row=1,column=1)
button8.config(font=("verdana",14))

button9=Button(root,text="9"(bg="#77DC45",fg="white",width=4,height=4))
button9.grid(row=1,column=2)
button9.config(font=("verdana",14))

add_button=Button(root,text="+"(bg="#77DC45",fg="white",width=4,height=4))
add_button.grid(row=1,column=0)
add_button.config(font=("verdana",14))

button4=Button(root,text="4"(bg="#77DC45",fg="white",width=4,height=4))
button4.grid(row=2,column=0)
button4.config(font=("verdana",14))

button5=Button(root,text="5"(bg="#77DC45",fg="white",width=4,height=4))
button5.grid(row=2,column=1)
button5.config(font=("verdana",14))

button6=Button(root,text="6"(bg="#77DC45",fg="white",width=4,height=4))
button6.grid(row=2,column=2)
button6.config(font=("verdana",14))

sub_button=Button(root,text="-"(bg="#77DC45",fg="white",width=4,height=4))
sub_button.grid(row=3,column=0)
sub_button.config(font=("verdana",14))

button1=Button(root,text="1"(bg="#77DC45",fg="white",width=4,height=4))
button1.grid(row=3,column=0)
button1.config(font=("verdana",14))

button2=Button(root,text="2"(bg="#77DC45",fg="white",width=4,height=4))
button2.grid(row=3,column=1)
button2.config(font=("verdana",14))

button3=Button(root,text="3"(bg="#77DC45",fg="white",width=4,height=4))
button3.grid(row=3,column=2)
button3.config(font=("verdana",14))

mul_button=Button(root,text="*"(bg="#77DC45",fg="white",width=4,height=4))
mul_button.grid(row=1,column=0)
mul_button.config(font=("verdana",14))

clear_button=Button(root,text="AC"(bg="#77DC45",fg="white",width=4,height=4))
clear_button.grid(row=4,column=0)
clear_button.config(font=("verdana",14))

zero_button=Button(root,text="0"(bg="#77DC45",fg="white",width=4,height=4))
zero_button.grid(row=4,column=1)
zero_button.config(font=("verdana",14))

equal_button=Button(root,text="="(bg="#77DC45",fg="white",width=4,height=4))
equal_button.grid(row=4,column=2)
equal_button.config(font=("verdana",14))

div_button=Button(root,text="/"(bg="#77DC45",fg="white",width=4,height=4))
div_button.grid(row=4,column=3)
div_button.config(font=("verdana",14))

root.mainloop()