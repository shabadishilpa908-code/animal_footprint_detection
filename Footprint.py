from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import datetime

# ---------------- WINDOW ----------------

root = Tk()
root.title("Advanced Animal Footprint Identification System")
root.geometry("1100x720")
root.configure(bg="#1e1e1e")

img = None
processed_img = None


# ---------------- IMAGE DISPLAY ----------------

def display_image(cv_img):

    if cv_img is None:
        return

    rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

    img_pil = Image.fromarray(rgb)

    img_pil = img_pil.resize((520,380), Image.LANCZOS)

    imgtk = ImageTk.PhotoImage(img_pil)

    image_label.configure(image=imgtk)
    image_label.image = imgtk


# ---------------- LOAD IMAGE ----------------

def load_image():
    global img

    path = filedialog.askopenfilename(filetypes=[("Images","*.jpg *.png *.jpeg")])

    if path == "":
        return

    img = cv2.imread(path)

    print("Image shape:", img.shape)

    display_image(img)


# ---------------- PREPROCESSING ----------------

def preprocess():
    global img, processed_img

    if img is None:
        messagebox.showerror("Error","Load image first")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray,(5,5),0)

    processed_img = blur

    display_image(cv2.cvtColor(blur,cv2.COLOR_GRAY2BGR))

    status_label.config(text="Preprocessing Complete")


# ---------------- SEGMENTATION ----------------

def segmentation():
    global processed_img

    if processed_img is None:
        messagebox.showerror("Error","Run preprocessing first")
        return

    ret,thresh = cv2.threshold(
        processed_img,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    kernel = np.ones((3,3),np.uint8)

    closing = cv2.morphologyEx(thresh,cv2.MORPH_CLOSE,kernel,iterations=3)

    processed_img = closing

    display_image(cv2.cvtColor(closing,cv2.COLOR_GRAY2BGR))

    status_label.config(text="Segmentation Complete")


# ---------------- FEATURE EXTRACTION ----------------

def feature_extraction():
    global processed_img

    if processed_img is None:
        messagebox.showerror("Error","Run segmentation first")
        return

    edges = cv2.Canny(processed_img,50,150)

    processed_img = edges

    display_image(cv2.cvtColor(edges,cv2.COLOR_GRAY2BGR))

    status_label.config(text="Edge Detection Complete")


# ---------------- ANIMAL IDENTIFICATION ----------------

def identify_animal(area, aspect_ratio):

    if area < 800:
        return "Rabbit 🐇"

    elif 800 <= area < 1200:
        return "Cat 🐱"

    elif 1200 <= area < 2000:
        return "Fox 🦊"

    elif 2000 <= area < 3000:
        return "Dog 🐶"

    elif 3000 <= area < 4500:
        return "Wolf 🐺"

    elif 4500 <= area < 6000:
        return "Deer 🦌"

    elif 6000 <= area < 8000:
        return "Leopard 🐆"

    elif 8000 <= area < 10000:
        return "Tiger 🐅"

    else:
        return "Bear 🐻"


# ---------------- DETECTION ----------------

def detect():
    global img, processed_img

    if processed_img is None:
        messagebox.showerror("Error","Run feature extraction first")
        return

    image = img.copy()

    contours,_ = cv2.findContours(
        processed_img,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    count = 0
    animals = []

    for cnt in contours:

        area = cv2.contourArea(cnt)

        if 600 < area < 8000:

            x,y,w,h = cv2.boundingRect(cnt)

            aspect_ratio = float(w)/h

            animal = identify_animal(area,aspect_ratio)

            animals.append(animal)

            cv2.rectangle(image,(x,y),(x+w,y+h),(0,255,0),2)

            cv2.putText(image,animal,(x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,(0,255,0),2)

            count += 1

    display_image(image)

    result_text.delete(1.0,END)

    result_text.insert(END,f"Footprints Detected : {count}\n\n")

    for a in animals:
        result_text.insert(END,f"Detected Animal : {a}\n")

    status_label.config(text="Detection Completed")


# ---------------- SAVE REPORT ----------------

def save_report():

    text = result_text.get(1.0,END)

    if text.strip()=="":
        messagebox.showerror("Error","No report to save")
        return

    filename = "Footprint_Report_"+str(datetime.datetime.now().date())+".txt"

    with open(filename,"w") as f:
        f.write(text)

    messagebox.showinfo("Saved","Report Saved Successfully")


# ---------------- RUN ALL ----------------

def run_all():

    preprocess()
    segmentation()
    feature_extraction()
    detect()


# ---------------- GUI ----------------

title = Label(root,
              text="Animal Footprint Identification System",
              font=("Arial",24,"bold"),
              bg="#1e1e1e",
              fg="white")
title.pack(pady=20)


image_label = Label(root, bg="gray")
image_label.pack(pady=15)



frame = Frame(root,bg="#1e1e1e")
frame.pack()

Button(frame,text="Load Image",width=15,command=load_image,bg="#4CAF50").grid(row=0,column=0,padx=10,pady=10)
Button(frame,text="Preprocess",width=15,command=preprocess,bg="#2196F3").grid(row=0,column=1,padx=10)
Button(frame,text="Segment",width=15,command=segmentation,bg="#2196F3").grid(row=0,column=2,padx=10)
Button(frame,text="Extract Features",width=15,command=feature_extraction,bg="#2196F3").grid(row=1,column=0,padx=10)

Button(frame,text="Detect Animal",width=15,command=detect,bg="#f44336").grid(row=1,column=1,padx=10)
Button(frame,text="Run All",width=15,command=run_all,bg="#ff9800").grid(row=1,column=2,padx=10)


# Result box
result_text = Text(root,height=8,width=70)
result_text.pack(pady=10)

Button(root,text="Save Report",width=20,command=save_report,bg="#9c27b0").pack()


status_label = Label(root,
                     text="Load Image to Start",
                     bd=1,
                     relief=SUNKEN,
                     anchor=W,
                     bg="white")
status_label.pack(fill=X,side=BOTTOM)


root.mainloop()