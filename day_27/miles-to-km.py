import tkinter as tk


def btn_clicked():
    miles = float(my_input.get())
    km = miles * 0.6214
    km_text_value.config(text=f"{km:.2f}")

# root = tk.Tk()
# root.option_add("*Font", "Arial 16")

window = tk.Tk()
window.title("Miles to Km")
window.minsize(width=300, height=150)
window.config(padx=20, pady=20)
window.option_add("*Font", "Arial 16")



my_input = tk.Entry(window,width=10, justify="center")
my_input.grid( column=1, row=0)
print(my_input.get())

miles_txt = tk.Label(window, text="Miles")
miles_txt.grid(column=2, row=0)

is_equal_text = tk.Label(window, text="is equal to")
is_equal_text.grid(column=0, row=1)

km_text_value = tk.Label(window, text="0")
km_text_value.grid(column=1, row=1)

km_text = tk.Label(text="Km")
km_text.grid(column=2, row=1)


calculate_btn = tk.Button(window)
calculate_btn["text"] = "Calculate"
calculate_btn.grid(column=1, row=2, pady=20)
calculate_btn["command"] = btn_clicked
# calculate_btn["fg"] = "blue"




window.mainloop()