import os
import pymupdf as fitz
import io
import pdfplumber
from PIL import Image
from Flowchart_to_text.flowchart_to_text import *
# from flowchart_to_text import *

output_dir="./Flowchart_to_text/all_images"
output_format="png"


def extract_flowchart_images_from_pdf(pdf_file_path, min_width=100, min_height=100):
    """Extract images from PDF and return all images that meet size criteria"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    pdf_file = fitz.open(pdf_file_path)
    saved_image_paths = []
    n = 1
    
    for page_index in range(len(pdf_file)):
        page = pdf_file[page_index]
        image_list = page.get_images(full=True)

        for image_index, img in enumerate(image_list, start=1):
            xref = img[0]
            base_image = pdf_file.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            image = Image.open(io.BytesIO(image_bytes))

            if image.width >= min_width and image.height >= min_height:
                save_path = os.path.join(output_dir, f"fig {n}.{output_format}")
                n += 1
                image.save(open(save_path, "wb"), format=output_format.upper())
                saved_image_paths.append(f"fig {n-1}.{output_format}")
            else:
                print(f"[-] Skipping image {image_index} on page {page_index+1} due to its small size.")

    return saved_image_paths


def pdf_redact(doc, page_num, rectangle, text):
    doc[page_num].add_redact_annot(rectangle)
    doc[page_num].apply_redactions()
    tw = fitz.TextWriter(doc[page_num].rect)
    tw.fill_textbox(rectangle, text)
    tw.write_text(doc[page_num])


def flowchart_to_text(file_path):
    """Extract and analyze flowchart images from PDF using Ollama"""
    pdf_file = fitz.open(file_path)
    flowchart_id_dict = {}
    
    # First, extract all images from the PDF
    extracted_images = extract_flowchart_images_from_pdf(file_path)
    
    nu = 1
    for page_num in range(len(pdf_file)):
        page_content = pdf_file[page_num]
        images = page_content.get_images(full=True)
        
        pdf_obj = pdfplumber.open(file_path)
        page = pdf_obj.pages[page_num]
        images_in_page = page.images
        page_height = page.height

        if images_in_page:
            for image in images_in_page:
                image_bbox = (image['x0'], page_height - image['y1'], image['x1'], page_height - image['y0'])
                pdf_redact(pdf_file, page_num, fitz.Rect(image_bbox), f"fig {nu}")
                image_name = f"fig {nu}.{output_format}"
                
                # Process the image with Ollama if it was extracted
                if image_name in extracted_images:
                    try:
                        text = flowchart_image_to_text("./Flowchart_to_text/all_images/" + image_name)
                        flowchart_id_dict[image_name.split(".")[0]] = str(text)
                    except Exception as e:
                        print(f"Error processing image {image_name}: {e}")
                        flowchart_id_dict[image_name.split(".")[0]] = f"Error processing image: {str(e)}"
                else:
                    flowchart_id_dict[image_name.split(".")[0]] = "Image not extracted or too small"
                
                nu += 1
        pdf_obj.close()

    pdf_file.save('./flowchart_to_text_output.pdf', deflate=True)
    pdf_file.close()
    print("Flowchart_id_dict")
    print(flowchart_id_dict)
    print("******************************************************************************")

    return flowchart_id_dict
#     print(flowchart_id_dict)

# flowchart_to_text('table_to_text_output.pdf')

