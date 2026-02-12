from tkinter import Frame, Listbox, Scrollbar, VERTICAL, RIGHT, LEFT, BOTH, Y, END


class FileListView(Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.listbox = Listbox(self, selectmode="extended")
        self.scrollbar = Scrollbar(self, orient=VERTICAL, command=self.listbox.yview)
        self.listbox.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side=RIGHT, fill=Y)
        self.listbox.pack(side=LEFT, fill=BOTH, expand=True)

    def update_file_list(self, files):
        self.listbox.delete(0, END)
        for file_name in files:
            self.listbox.insert(END, file_name)

    def get_selected_files(self):
        selection = self.listbox.curselection()
        return [self.listbox.get(index) for index in selection]

    def clear_selection(self):
        self.listbox.selection_clear(0, END)