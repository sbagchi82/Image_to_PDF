import io

import streamlit as st
from PIL import Image, ImageOps


SUPPORTED_TYPES = ["png", "jpg", "jpeg", "bmp", "webp"]


def load_rgb_images(uploaded_files):
    return [
        ImageOps.exif_transpose(Image.open(uploaded_file)).convert("RGB")
        for uploaded_file in uploaded_files
    ]


def join_images(images, direction="horizontal", gap=0, background="white"):
    if not images:
        raise ValueError("At least one image is required.")

    images = [image.convert("RGBA") for image in images]
    background_color = {
        "white": (255, 255, 255, 255),
        "black": (0, 0, 0, 255),
        "transparent": (0, 0, 0, 0),
    }[background]

    if direction == "horizontal":
        common_height = max(image.height for image in images)
        resized = [
            image.resize(
                (round(image.width * common_height / image.height), common_height),
                Image.Resampling.LANCZOS,
            )
            for image in images
        ]
        width = sum(image.width for image in resized) + gap * (len(resized) - 1)
        canvas = Image.new("RGBA", (width, common_height), background_color)

        x_offset = 0
        for image in resized:
            canvas.alpha_composite(image, (x_offset, 0))
            x_offset += image.width + gap
    else:
        common_width = max(image.width for image in images)
        resized = [
            image.resize(
                (common_width, round(image.height * common_width / image.width)),
                Image.Resampling.LANCZOS,
            )
            for image in images
        ]
        height = sum(image.height for image in resized) + gap * (len(resized) - 1)
        canvas = Image.new("RGBA", (common_width, height), background_color)

        y_offset = 0
        for image in resized:
            canvas.alpha_composite(image, (0, y_offset))
            y_offset += image.height + gap

    return canvas


st.title("Image Tools")

pdf_tab, join_tab = st.tabs(["Image to PDF", "Join Images"])

with pdf_tab:
    st.write("Upload one or more images (JPG, PNG, BMP, WebP) to combine them into a PDF.")

    pdf_files = st.file_uploader(
        "Choose images",
        type=SUPPORTED_TYPES,
        accept_multiple_files=True,
        key="pdf_uploader",
    )

    if pdf_files and st.button("Convert to PDF", key="convert_pdf"):
        images = load_rgb_images(pdf_files)

        pdf_buffer = io.BytesIO()
        images[0].save(
            pdf_buffer,
            format="PDF",
            save_all=True,
            append_images=images[1:],
        )

        st.success("Conversion complete!")
        st.download_button(
            label="Download PDF",
            data=pdf_buffer.getvalue(),
            file_name="converted.pdf",
            mime="application/pdf",
            key="download_pdf",
        )

with join_tab:
    st.write("Upload images and join them side-by-side or vertically.")

    join_files = st.file_uploader(
        "Choose images",
        type=SUPPORTED_TYPES,
        accept_multiple_files=True,
        key="join_uploader",
    )

    if join_files:
        direction = st.radio(
            "Join direction",
            ["Horizontal", "Vertical"],
            horizontal=True,
            key="join_direction",
        )
        gap = st.slider("Gap between images (pixels)", 0, 100, 10, key="join_gap")
        background = st.selectbox(
            "Background",
            ["White", "Black", "Transparent"],
            key="join_background",
        )

        col1, col2 = st.columns(2)
        with col1:
            output_format = st.selectbox("Download format", ["PNG", "JPEG"], key="join_format")
        with col2:
            jpeg_quality = st.slider(
                "JPEG quality",
                1,
                100,
                90,
                disabled=output_format == "PNG",
                key="join_quality",
            )

        if st.button("Join images", key="join_images"):
            source_images = [
                ImageOps.exif_transpose(Image.open(join_file))
                for join_file in join_files
            ]
            joined = join_images(
                source_images,
                direction=direction.lower(),
                gap=gap,
                background=background.lower(),
            )

            st.success("Images joined!")
            st.image(joined, caption="Joined image", use_container_width=True)

            output_buffer = io.BytesIO()
            if output_format == "PNG":
                output_image = joined
                output_image.save(output_buffer, format="PNG")
                mime = "image/png"
                file_name = "joined.png"
            else:
                output_image = joined.convert("RGB")
                output_image.save(output_buffer, format="JPEG", quality=jpeg_quality)
                mime = "image/jpeg"
                file_name = "joined.jpg"

            st.download_button(
                label=f"Download {output_format}",
                data=output_buffer.getvalue(),
                file_name=file_name,
                mime=mime,
                key="download_joined",
            )
