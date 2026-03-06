import tkinter as tk

def button_click():
    print("Button clicked")

    #Crate the main application window 
root = tk.Tk()
root.title("Sample Tkinter Application")

#Create a button winget
button = tk.Button(root, text="Click Me!", command=button_click)
button.pack(pady=10)

#Run the tkinter event loop
root.mainloop()