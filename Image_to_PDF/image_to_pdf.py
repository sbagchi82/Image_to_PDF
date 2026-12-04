import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

def convert_images_to_pdf():
    # 1. Open file dialog to select one or more images
    file_paths = filedialog.askopenfilenames(
        title="Select Image(s)",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp")]
    )
    
    if not file_paths:
        return  # User canceled selection

    # 2. Ask where to save the resulting PDF
    save_path = filedialog.asksaveasfilename(
        title="Save PDF As",
        defaultextension=".pdf",
        filetypes=[("PDF File", "*.pdf")]
    )
    
    if not save_path:
        return  # User canceled save

    try:
        # 3. Open images and convert to RGB (required for PDF format)
        images = [Image.open(path).convert("RGB") for path in file_paths]
        
        # 4. Save the first image and append any additional images as extra pages
        first_image = images[0]
        extra_images = images[1:]
        first_image.save(save_path, save_all=True, append_images=extra_images)
        
        messagebox.showinfo("Success", f"PDF saved successfully to:\n{save_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to convert image:\n{e}")

# Build the simple GUI window
root = tk.Tk()
root.title("Image to PDF Converter")
root.geometry("320x150")

label = tk.Label(root, text="Convert JPG, PNG, or WebP to PDF", pady=20)
label.pack()

convert_btn = tk.Button(
    root, 
    text="Select Image(s) & Convert", 
    command=convert_images_to_pdf, 
    padx=15, 
    pady=8
)
convert_btn.pack()

root.mainloop()