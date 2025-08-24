import tkinter as tk
from gui.login_gui import iniciar_gui_login

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide the root window initially
    iniciar_gui_login(root)
    root.mainloop()
