import tkinter as tk
#import requests

HEIGHT = 500
WIDTH = 600

root = tk.Tk()

canvas = tk.Canvas(root, height=HEIGHT, width=WIDTH)
canvas.pack()

background_image = tk.PhotoImage(file='PNG_transparency_demonstration_1.png')
background_label = tk.Label(root, image=background_image)
background_label.place(relwidth=1, relheight=1)

frame1 = tk.Frame(root, bg='#80c1ff', bd=5)
frame1.place(relx=0.5, rely=0.1, relwidth=0.75, relheight=0.1, anchor='n')

label = tk.Label(frame1, text='Hello')
label.place(x = 40, y = 60)

entry = tk.Entry(frame1, font=40)
entry.place(relwidth=0.65, relheight=1)

frame2 = tk.Frame(root, bg='#80c1ff', bd=5)
frame2.place(relx=0.5, rely=0.2, relwidth=0.75, relheight=0.1, anchor='n')

entry = tk.Entry(frame2, font=40)
entry.place(relwidth=0.65, relheight=1)

frame3 = tk.Frame(root, bg='#80c1ff', bd=5)
frame3.place(relx=0.5, rely=0.3, relwidth=0.75, relheight=0.1, anchor='n')

entry = tk.Entry(frame3, font=40)
entry.place(relwidth=0.65, relheight=1)

frame4 = tk.Frame(root, bg='#80c1ff', bd=5)
frame4.place(relx=0.5, rely=0.4, relwidth=0.75, relheight=0.1, anchor='n')

button = tk.Button(frame4, text="Calculate", font=40)
button.place(relx=0.3, relheight=1, relwidth=0.3)

#lower_frame = tk.Frame(root, bg='#80c1ff', bd=10)
#lower_frame.place(relx=0.5, rely=0.25, relwidth=0.75, relheight=0.6, anchor='n')



root.mainloop()
