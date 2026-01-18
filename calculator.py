from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
root=Tk()
root.title("denomination calculator")
root.configure(bg="light blue")
root.geometry("650x400")
upload=Image.open("money.png")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)
lable=Label(root,image=image,bg="light blue")
lable.place(x=180,y=20)
lable1=Label(root,text="Hey! user welcome to denomination calculatior",bg="light blue")
lable1.place(relx=0.5,y=340,anchor=CENTER)

def msg():
    msgbox=messagebox.showinfo("alert","do you want to calculate the demointion count")
    if msgbox=="ok":
        topwin()
button1=Button(root,text="let's get started",command=msg,bg="brown",fg="white")
button1.place(x=260,y=360)
def topwin():
    top=Toplevel()
    top.title("denomination counter")
    top.configure(bg="light grey")
    top.geometry("600x350")
    lable=Label(top,text="enter total amount",bg="light grey")
    entry=Entry(top)
    lbl=Label(top,text="here are the number of notes of each denomination",bg="light grey")
    l1=Label(top,text="2000",gb="light grey")
    l2=Label(top,text="500",gb="light grey")
    l3=Label(top,text="100",gb="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    def calculator():
        try:
            global amonut
            amount = int(entry.get())
            note2000=amount//2000
            amount%=2000
            note500=amount//500
            amount%=500
            note100=amount//100
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t1.insert(END,str(note2000))
            t2.insert(END,str(note500))
            t3.insert(END,str(note100))