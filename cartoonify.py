
import cv2
import easygui
import numpy as np
import imageio
import sys
import matplotlib.pyplot as plt
import os
import tkinter as tk
from tkinter import filedialog
from tkinter import *
from PIL import ImageTk, Image

def upload():
    ImagePath = easygui.fileopenbox()
    cartoonify(ImagePath)

def cartoonify(ImagePath):
    originalmage = cv2.imread(ImagePath)
    originalmage = cv2.cvtColor(originalmage, cv2.COLOR_BGR2RGB)

    if originalmage is None:
        print("Cannot find image")
        sys.exit()

    ReSized1 = cv2.resize(originalmage, (960,540))

    grayScaleImage = cv2.cvtColor(originalmage, cv2.COLOR_BGR2GRAY)
    ReSized2 = cv2.resize(grayScaleImage, (960,540))

    smoothGrayScale = cv2.medianBlur(grayScaleImage,5)
    ReSized3 = cv2.resize(smoothGrayScale,(960,540))

    getEdge = cv2.adaptiveThreshold(
        smoothGrayScale,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,
        9
    )
    ReSized4 = cv2.resize(getEdge,(960,540))

    colorImage = cv2.bilateralFilter(originalmage,9,300,300)
    ReSized5 = cv2.resize(colorImage,(960,540))

    cartoonImage = cv2.bitwise_and(colorImage,colorImage,mask=getEdge)
    ReSized6 = cv2.resize(cartoonImage,(960,540))

    images=[ReSized1,ReSized2,ReSized3,ReSized4,ReSized5,ReSized6]

    fig, axes = plt.subplots(
        3,2,
        figsize=(8,8),
        subplot_kw={'xticks':[], 'yticks':[]}
    )

    for i, ax in enumerate(axes.flat):
        ax.imshow(images[i], cmap='gray')

    plt.show()

    save(ReSized6, ImagePath)

def save(cartoon, ImagePath):
    newName="cartoonified_Image"
    path1=os.path.dirname(ImagePath)
    extension=os.path.splitext(ImagePath)[1]
    path=os.path.join(path1,newName+extension)

    cv2.imwrite(path,cv2.cvtColor(cartoon,cv2.COLOR_RGB2BGR))

    print("Image saved at:", path)

top=tk.Tk()
top.geometry('400x400')
top.title('Cartoonify Your Image')
top.configure(background='white')

label=Label(top,background='#CDCDCD', font=('calibri',20,'bold'))
label.pack()

upload_btn=Button(
    top,
    text="Cartoonify an Image",
    command=upload,
    padx=10,
    pady=5
)

upload_btn.configure(
    background='#364156',
    foreground='white',
    font=('calibri',10,'bold')
)

upload_btn.pack(side=TOP,pady=50)

top.mainloop()
