from tkinter import messagebox, simpledialog, Tk

class ConfirmationDialog:
    def __init__(self, master):
        self.master = master

    def confirm_action(self, message):
        response = messagebox.askyesno("Confirmation", message)
        return response

    def get_user_input(self, prompt):
        user_input = simpledialog.askstring("Input", prompt)
        return user_input

    def show_message(self, title, message):
        messagebox.showinfo(title, message)