#!/usr/bin/envpython
import Tkinter as tk
import turtle

class Application(tk.Frame):
	def __init__(self,master=None):
		super(tk.Frame).__init__(master)
		self.pack()
		self.create_widgets()
	
	def create_widgets(self):
		self.hi_there=tk.Button(self)
		self.hi_there["text"]="Hell oWorld\nClick Me!"
		self.hi_there["command"]=self.say_hi
		self.hi_there.pack(side="bottom")

		self.quit=tk.Button(self,text="QUIT",fg="red",command=root.destroy)
		self.quit.pack(side="top")

	def say_hi(self):
		print("Hi there, everyone!")

root=tk.Tk()
app=Application(master=root)
app.mainloop()


#print"HelloWorld!"
#print"ThisisaPythonprogram."

#deftest():
#	return10

#final=test()
#printfinal*2

#window=turtle.Screen()
#bgcolor()color()pensize()penup()pendown()
#bob=turtle.Turtle()
#bob.right(90)
#bob.forward(150)
#bob.left(90)
#bob.forward(75)
#bob.penup()

#bob.forward(100)
#bob.pendown()
#bob.forward(100)
#window.exitonclick()



