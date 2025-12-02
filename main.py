import time
import random
import names
import aiwrite
import textwrite
import tkinter as tk


root= tk.Tk()

canvas1 = tk.Canvas(root, width = 300, height = 300)
canvas1.pack()
print("By @wekv, @DeclanBrown3, and Major McNugget\n")
__author__ = "@wekv, @DeclanBrown3, and MajorMcNugget"
__copyright__ = "Copyright © February 25-?, 2022"
__license__ = "Free To Play"
__version__ = "1.0.0"

print(__copyright__ + " " + __author__ + ". " + __license__ + ", Version " + __version__ + ". Only licensable and/or useable with permission. \n \n \n \n")

label1 = tk.Label(root, text= 'By Matthew Mampuzha, Declan Brown, and Major McNugget\n', fg='green', font=("Comic Sans MS", 12, 'bold'))
canvas1.create_window(150, 275, window=label1)

label2 = tk.Label(root, text= __copyright__ + " " + __author__ + ". " + __license__ + ", \nVersion " + __version__ + ". Only licensable and/or useable with permission. \n \n \n \n", fg='green', font=('helvetica', 7, 'bold'))
canvas1.create_window(150, 325, window=label2)

gg = " "
guesses = 0;
# Here is the code for 6 digit Guess The Number
print("Welcome to 6 digit GUESS THE NUMBER!!\n")
randomnumber = random.randint(100000, 999999)
print("What is your guess for the six-digit number? ")

label3 = tk.Label(root, text= 'Welcome to 6 digit GUESS THE NUMBER!!\n', fg='green', font=('consola', 11, 'bold'))
canvas1.create_window(150, 100, window=label3)

label4 = tk.Label(root, text= 'What is your guess for the six-digit number?\n', fg='green', font=('helvetica', 9, 'bold'))
canvas1.create_window(150, 125, window=label4)
T = tk.Text(root, height = 5, width = 20)
canvas1.create_window(150, 175, window=T)

lbl = tk.Label(root, text = "")

res = " ";

def printInput():
  global guesses;
  global gg;
  global res;
  inp = T.get(1.0, "end-1c")
  res = inp.isnumeric()
  if res == True:
    if int(inp) > randomnumber:
      gg = "Too high! "
      guesses = guesses + 1;
    elif int(inp) < randomnumber:
      gg = "Too low! "
      guesses = guesses + 1;
    else:
      gg = "Correct! You win! It took you " + str(guesses) + " tries to get it right.";
  else:
    gg = "That isn't a number! "
  lbl.config(text = gg)








printButton = tk.Button(root,
                        text = "Guess!", 
                        command = printInput)

canvas1.create_window(150, 235, window=printButton)

canvas1.create_window(150, 50, window=lbl)
# Here is the code for the AI Free Writer
f = aiwrite.hi()
f2 = aiwrite.hi()
print(f)
print(f2)
textwrite.edit_text_file(f);
textwrite.edit_text_file(f2);
