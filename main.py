import os

from matplotlib.widgets import Button
from tkinter import *
from PIL import Image, ImageTk   # ADDED

root=Tk()
root.geometry("1366x768")
root.title("Animal Footprint")
root.configure(bg="black")

# ===== BACKGROUND IMAGE (ADDED) =====
bg_img = Image.open("image.jpg")
bg_img = bg_img.resize((1366, 768))
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
# ===================================

def Start_Classfication():
    os.system("python Footprint.py")
    print("Start_Menu step running...")

b1 = Button(root, text="Start_Classfication", font=("Gergio", 14), bg="#76bcf4", command=Start_Classfication)
b1.place(x=1300, y=700)
b1.lift()   # ADDED

root.mainloop()

