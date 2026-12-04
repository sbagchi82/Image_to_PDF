import io
import streamlit as st
from PIL import Image

st.title("Image to PDF Converter")
st.write("Upload one or more images (JPG, PNG, WebP) to combine them into a PDF.")

uploaded_files = st.file_uploader(
    "Choose images", 
    type=["png", "jpg", "jpeg", "bmp", "webp"], 
    accept_multiple_files=True
)

if uploaded_files:
    if st.button("Convert to PDF"):
        # Convert all uploaded images to RGB
        images = [Image.open(file).convert("RGB") for file in uploaded_files]

        # Save the PDF into an in-memory buffer instead of a local folder
        pdf_buffer = io.BytesIO()
        images[0].save(
            pdf_buffer, 
            format="PDF", 
            save_all=True, 
            append_images=images[1:]
        )

        st.success("Conversion complete!")

        # Provide a browser download button for the user
        st.download_button(
            label="Download PDF",
            data=pdf_buffer.getvalue(),
            file_name="converted.pdf",
            mime="application/pdf"
        )
