import tkinter as tk
from tkinter import messagebox,filedialog
from pypdf import  PdfWriter
import os

def select_pdfs():
    files = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF files", "*.pdf")]
    )
    if files:
        pdf_list.delete(0, tk.END)
        for file in files:
            pdf_list.insert(tk.END, file)
            
def merge_pdfs():
    pdf_files = pdf_list.get(0, tk.END)
    if not pdf_files:
        messagebox.showwarning("No files selected", "Please select PDF files to merge.")
        return

    output_file = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        title="Save merged PDF as"
    )
    if not output_file:
        return

    try:
        pdf_writer = PdfWriter()
        for pdf_file in pdf_files:
            pdf_writer.append(pdf_file)
        
        with open(output_file, 'wb') as out_file:
            pdf_writer.write(out_file)

        messagebox.showinfo("Success", f"Merged PDF saved as: {output_file}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while merging PDFs: {e}")
        
root = tk.Tk()
root.title("PDF Merger")
root.geometry("500x400")

select_button = tk.Button(root, text="Select PDF Files", command=select_pdfs)
select_button.pack(pady=10)

pdf_list = tk.Listbox(root, selectmode=tk.MULTIPLE, width=60, height=15)
pdf_list.pack(pady=10)

merge_button = tk.Button(root, text="Merge PDFs", command=merge_pdfs)
merge_button.pack(pady=10)

root.mainloop()
            
