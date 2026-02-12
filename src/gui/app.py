from pathlib import Path
from tkinter import Tk, Frame, Label, Button, messagebox
from src.gui.components.confirmation_dialog import ConfirmationDialog
from src.gui.components.file_list_view import FileListView
from src.ocr_processor import process_json_files

class App:
    def __init__(self, master):
        self.master = master
        self.master.title("OCR PDF Processor")
        self.master.geometry("600x400")

        self.frame = Frame(self.master)
        self.frame.pack(fill="both", expand=True)

        self.label = Label(self.frame, text="Files to Process")
        self.label.pack(pady=10)

        self.file_list_view = FileListView(self.frame)
        self.file_list_view.pack(fill="both", expand=True)

        self.process_button = Button(self.frame, text="Process Files", command=self.process_files)
        self.process_button.pack(pady=10)

        self.sample_dir = Path(__file__).resolve().parents[2] / "data" / "sample_inputs"
        self.load_files()

    def load_files(self):
        if not self.sample_dir.exists():
            messagebox.showwarning("Missing Data", "Sample input directory was not found.")
            return

        json_files = [f.name for f in self.sample_dir.iterdir() if f.suffix == '.json']
        self.file_list_view.update_file_list(sorted(json_files))

    def process_files(self):
        selected_files = self.file_list_view.get_selected_files()
        if not selected_files:
            messagebox.showwarning("No Selection", "Please select files to process.")
            return

        confirmation = ConfirmationDialog(self.master)
        if not confirmation.confirm_action(f"Process {len(selected_files)} files?"):
            return

        for file_name in selected_files:
            json_path = self.sample_dir / file_name
            try:
                process_json_files(json_path)
            except Exception as exc:
                messagebox.showerror("Processing Error", f"Could not process {file_name}: {exc}")
        messagebox.showinfo("Processing Complete", "Selected files have been processed.")


def run_app(settings=None):
    root = Tk()
    App(root)
    root.mainloop()

if __name__ == "__main__":
    root = Tk()
    app = App(root)
    root.mainloop()