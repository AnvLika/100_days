from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
FONT = ("Arial", 16)

CANVAS_WIDTH = 200; CANVAS_HEIGHT = 200; HALF_CANVAS_WIDTH = CANVAS_WIDTH / 2; HALF_CANVAS_HEIGHT = CANVAS_HEIGHT / 2
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_pass():
    """ Generates the password str with shuffled  8-10 letters | 2-4 numbers | 2-4 symbols """

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers
    random.shuffle(password_list)
    password_generated = ''.join(password_list)
    pass_input.delete(0, END)
    pass_input.insert(0,password_generated)
    pyperclip.copy(password_generated) # save a password into clipboard
# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_password_function():
    """ Saves email, site and password into the file"""
    email = email_input.get()
    site = web_site_input.get()
    password = pass_input.get()
    new_data = {
        site : {
            "email": email,
            "password" : password,
        }
    }

    def check_password():
        with open("passwords.json", "r") as file_with_password:
            data_passwords = json.load(file_with_password)  # read data from the file
            data_passwords.update(new_data)  # update old data with the new data
        with open("passwords.json", "w") as file_with_password:
            json.dump(data_passwords, file_with_password, indent=4)  # save updated data

    if not email or not site or not password:
        messagebox.showerror("Error", "Please fill all fields")
    else:
        try:
            check_password()
        except (FileNotFoundError,json.decoder.JSONDecodeError):
            with open("passwords.json", "w") as file_with_password_:
                json.dump(new_data, file_with_password_, indent=4)  # save updated data


        pass_input.delete(0, END)
        web_site_input.delete(0, END)


# ---------------------------- search password ------------------------------- #

def search_pass():
    site = web_site_input.get()
    try:
        with open("passwords.json", "r") as file_with_password:
            data_passwords = json.load(file_with_password)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="Password file not found.")
    else:
        if site in data_passwords:
            password_from_file = data_passwords[site]["password"]
            email_from_file = data_passwords[site]["email"]
            pass_input.delete(0, "end")
            email_input.delete(0,END)
            email_input.insert(0, email_from_file)
            pyperclip.copy(password_from_file)
            messagebox.showerror("Found", f"Password copied to clipboard for site :\n {site}")

        else:
            print(f"No details for {site} exists.")
            messagebox.showerror("Error", f"There are no details for this site : \n {site}")





# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20, bg="white")

'''LOGO >> row 0'''
logo = PhotoImage(file="logo.png")
canvas = Canvas(width=CANVAS_WIDTH, height=CANVAS_HEIGHT, highlightthickness=0, bg = "white")
canvas.create_image(HALF_CANVAS_WIDTH, HALF_CANVAS_HEIGHT, image=logo)
canvas.grid(row=0, column=1)

'''WEBSITE + input >> row 1'''
web_site = Label(text="Website: ", fg="black", bg="white",pady=10)
web_site.grid(row=1, column=0,sticky="e")
web_site_input = Entry(window, highlightthickness=0, fg="black", bg="white", font = FONT)#,width=40
web_site_input.grid(row=1, column = 1,sticky="w")
web_site_input.focus()

find_password =  Button(window, text="             Search            ", command=search_pass,
                        pady=3, bd=1, relief="groove",padx=3,
                        highlightthickness=0, highlightbackground="white", justify="right")


# generate_passwoButton(window, text="Generate password",
#                           command=generate_pass, pady=3,
#                             padx=3, bd=1, relief="groove",
#                             highlightthickness=0, highlightbackground="white")

find_password.grid(row=1, column=2,sticky="w")

'''Email/Username + input >> row 2'''
email_label = Label(window, text="Email/Username:", bg="white", fg="black",pady=10)
email_label.grid(row=2, column=0,sticky="e")
email_input = Entry(window, highlightthickness=0, fg="black", bg="white",width=40,font = FONT)
email_input.grid(row=2, column=1, sticky="w",columnspan = 2)
email_input.insert(0, "dn240686nas@gmail.com")

''' "Password:" + input + btn "Generate password" >> row 3 '''
pass_label = Label(window, text="Password: ", fg="black", bg="white",pady= 10)
pass_label.grid(row=3, column=0,sticky="e")

pass_input = Entry(window, highlightthickness=0, fg="black", bg="white",font=FONT)
pass_input.grid(row=3, column=1,sticky="w")

generate_password =  Button(window, text="  Generate password  ",
                            command=generate_pass, pady=3,
                            padx=3, bd=1, relief="groove",
                            highlightthickness=0, highlightbackground="white")
generate_password.grid(row=3, column=2,sticky="w")

'''btn Add password'''
add_pass_btn =   Button(window, text="Add Password", command=add_password_function, pady=3, padx=3, bd=1, width=36, highlightthickness=0, relief="groove",highlightbackground="white")
add_pass_btn.grid(row=4, column=1,columnspan=2,sticky="ew") #,

window.mainloop()