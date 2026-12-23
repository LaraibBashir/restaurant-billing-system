import tkinter as tk
from PIL import Image, ImageTk
import subprocess

class GPTApp:
    def __init__(self, master):
        self.master = master
        master.title("Restaurant Management System")
        master.configure(bg="white")

        # Load images
        left_image_path = "left.jpg"
        right_image_path = "right.jpg"
        self.left_image = Image.open(left_image_path).resize((400, 600))
        self.right_image = Image.open(right_image_path).resize((400, 600))

        self.left_image_tk = ImageTk.PhotoImage(self.left_image)
        self.right_image_tk = ImageTk.PhotoImage(self.right_image)

        # Left image label
        self.left_label = tk.Label(master, image=self.left_image_tk, bg="white")
        self.left_label.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # Menu frame
        self.menu_frame = tk.Frame(master, padx=100, pady=10, bg="white")
        self.menu_frame.grid(row=0, column=1, sticky="nsew")


        # Restaurant name and greetings
        restaurant_label = tk.Label(self.menu_frame, text=" Welcome \n to \n SSUET \n Restaurant ", font=("Arial", 64, "bold"), fg="brown",bg="white")
        restaurant_label.pack(pady=(150, 10))  


        self.right_label = tk.Label(master, image=self.right_image_tk, bg="white")
        self.right_label.grid(row=0, column=2, padx=20, pady=20, sticky="e")

        # Continue and exit buttons
        self.continue_button = tk.Button(master, text="ORDER", command=self.on_continue, font=("Arial", 16, "bold"), fg="black", bd=5,bg="SteelBlue1")
        self.continue_button.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        self.exit_button = tk.Button(master, text="EXIT", command=self.on_exit, font=("Arial", 16, "bold"), fg="white", bd=5,bg="brown")
        self.exit_button.grid(row=2, column=1, padx=10, pady=30, sticky="nsew")

        # Configure grid weights for responsiveness
        master.grid_rowconfigure(0, weight=1)
        master.grid_columnconfigure(1, weight=1)

    def on_continue(self):
        subprocess.Popen(["python", "main.py"])

    def on_exit(self):
        self.master.destroy()
        self.left_image.close()
        self.right_image.close()

def main():
    root = tk.Tk()
    app = GPTApp(root)
    root.attributes('-fullscreen', True)
    root.mainloop()

if __name__ == "__main__":
    main()
