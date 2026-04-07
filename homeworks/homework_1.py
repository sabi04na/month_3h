import tkinter as tk


window = tk.Tk()
window.title("Счётчик нажатий")
window.geometry("300x150")

count = 0  

def on_click():
    global count  
    count += 1
    text_hello.config(text=f"Нажато: {count} раз")

text_hello = tk.Label(window, text="Нажато: 0 раз", font=("Georgia", 20))
text_hello.pack(pady=30)
button = tk.Button(window, text="Нажми меня!", font=("Arial", 14), command=on_click)
button.pack()

window.mainloop()