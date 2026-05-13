import tkinter as tk

def btn_clicked():
    print("I have been clicked")
    test = my_input.get()
    print(test)
    label.config(text=test)

window = tk.Tk()
window.title("my gui program")
window.minsize(width=400, height=300)
window.config(padx=20, pady=20)

'''label'''
label = tk.Label(text =  "i am a label", font=("Arial", 25))
label.grid(column=0, row=0)
label.config(text = "New text",padx=50, pady=20)

'''btn'''
button = tk.Button(text = "click me", command = btn_clicked)
button.grid(column=1, row=1)
new_button = tk.Button(text = "new button", command = btn_clicked)
new_button.grid(column=2, row=0)



'''entry'''
my_input = tk.Entry(width=10)
my_input.grid(column=2, row=3)
print(my_input.get())


''' pack place grid - the way element placed on the page
place - presize positioning
place > label.place(width=200   , height=300)

grid > columns and rows as many as you want 
        label.grid(column=0, row=0)

'''
window.mainloop()


