#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp


with open ("/start-from-day-16/day_24/Mail Merge Project Start/Input/Names/invited_names.txt", "r") as file:

    names = file.readlines()
    print(names[1])

with open ("/start-from-day-16/day_24/Mail Merge Project Start/Input/Letters/starting_letter.txt", "r") as file:
    template = file.read()

for name in names:
    new_name = name.strip()
    invitation = template.replace("[name]", new_name)
    with open (f"/start-from-day-16/day_24/Mail Merge Project Start/Output/ReadyToSend/invetation for {new_name}", "w") as file:
        file.write(invitation)


