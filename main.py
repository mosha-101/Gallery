import tkinter as tk
from tkinter import messagebox,Toplevel
from PIL import Image, ImageTk
 
class ImageGallery:
    def __init__(self,root,image):
      self.root=root
      self.root.title("Simple Gallery")
      self.image=image
      self.index=0

      self.label=tk.Label(root)
      self.label.pack()

      btn_frame=tk.Frame(root)
      btn_frame.pack()

      tk.Button(btn_frame,text="Previous", command=self.show_prev).grid(row=0,column=0,padx=5)
      tk.Button(btn_frame,text="Next", command=self.show_next).grid(row=0,column=1,padx=5)
      tk.Button(btn_frame,text="Open in top window", command=self.open_top).grid(row=0,column=3,padx=5)


      self.show_image()

def show_image(self):
    try:
       img=Image.open(self.image[self.index])
    except Exception as e:
       messagebox.showerror("Error",f"Failed to load image:\n {e}")
def show_prev(self):
   if self.index > 0:
      self.index = 1
      self.show_image()
   else:
      messagebox.showinfo("Info","This is the first image.")

def show_next(self):
   if self.index < len(self.image)-1:
       self.index += 1
       self.show_image()
   else:
      messagebox.showinfo("Info","This is the last image.")
   
def open_top(self):
   top=Toplevel(self.root)
   top.title("Image in Top Window")
   try:
      img=Image.open(self.image[self.index])
      img=img.resize((400,400), Image.ANTIALIAS)
      photo=ImageTk.PhotoImage(img)
      label=tk.Label(top,image=photo)
      label.image=photo
      label.pack()
   except Exception as e:
      messagebox.showerror("Error","Failed to load image:\n {e}")
if __name__=="__main__":
   root=tk.Tk()
   images=["download (1).jpg","download (2).jpg","download.jpg"]
   gallery=ImageGallery(root,images)
   root.mainloop()