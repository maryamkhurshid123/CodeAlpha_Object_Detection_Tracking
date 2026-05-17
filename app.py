import gradio as gr
from transformers import pipeline
from PIL import Image, ImageDraw, ImageOps

# 1. Model load (DETR ResNet-50)
detector = pipeline("object-detection", model="facebook/detr-resnet-50")

def detect_and_label(img):
    if img is None:
        return None, "No image uploaded."
    
    # Image Orientation Fix
    img = ImageOps.exif_transpose(img)
    output_image = img.copy()
    draw = ImageDraw.Draw(output_image)
    
    # AI Detection Process
    results = detector(img)
    text_details = []
    
    for res in results:
        box = res['box']
        label = res['label'].upper()
        score = res['score']
        
        xmin, ymin, xmax, ymax = box['xmin'], box['ymin'], box['xmax'], box['ymax']
        
        # Professional Neon Green Bounding Box
        draw.rectangle([xmin, ymin, xmax, ymax], outline="#00FF00", width=4)
        
        # Professional Corner Accents
        offset = 15
        draw.line([(xmin, ymin), (xmin + offset, ymin)], fill="#00FF00", width=8)
        draw.line([(xmin, ymin), (xmin, ymin + offset)], fill="#00FF00", width=8)
        draw.line([(xmax, ymax), (xmax - offset, ymax)], fill="#00FF00", width=8)
        draw.line([(xmax, ymax), (xmax, ymax - offset)], fill="#00FF00", width=8)
        
        # Label Logic
        name = "HUMAN" if label == "PERSON" else label
        full_label = f"{name} {int(score*100)}%"
        
        draw.rectangle([xmin, ymin - 25, xmin + (len(full_label) * 10), ymin], fill="#00FF00")
        draw.text((xmin + 5, ymin - 20), full_label, fill="black")
        
        text_details.append(full_label)
    
    summary = "System Scan: " + ", ".join(text_details) if text_details else "No objects identified."
    return output_image, summary

# 2. Custom CSS
custom_css = """
#main-container {background-color: #0b0f19; padding: 25px; border-radius: 15px; border: 1px solid #1a202c;}
#title-text {color: #00FF00; font-family: 'Courier New', monospace; text-align: center; text-shadow: 0 0 10px #00FF00;}
.gr-button-primary {
    background: linear-gradient(90deg, #00b09b 0%, #96c93d 100%) !important;
    border: none !important;
    color: black !important;
    font-weight: bold !important;
}
.gr-button-primary:hover {transform: scale(1.02); box-shadow: 0 0 15px #00FF00;}
#logs-box textarea {background-color: #1a202c !important; color: #00FF00 !important; border: 1px solid #333 !important;}
"""

# 3. UI Construction
with gr.Blocks(css=custom_css, theme=gr.themes.Default()) as demo:
    with gr.Column(elem_id="main-container"):
        gr.HTML("""
            <div id='header'>
                <h1 id='title-text'>🔍 NEURAL SCANNER v2.0 🛡️</h1>
                <p style='text-align: center; color: #888; font-family: sans-serif;'>Advanced Real-time Object Identification</p>
            </div>
        """)
        
        with gr.Row():
            input_img = gr.Image(type="pil", label="Input Feed")
            output_img = gr.Image(type="pil", label="Analyzed Output")
        
        status_box = gr.Textbox(label="System Logs", placeholder="Awaiting visual input...", elem_id="logs-box")
        
        btn = gr.Button("INITIATE SCAN ⚡", variant="primary")
        
        # CRITICAL FIX: show_progress="hidden" yahan lagaya hai
        btn.click(
            fn=detect_and_label,
            inputs=input_img,
            outputs=[output_img, status_box],
            show_progress="hidden"
        )
        
        # Footer
        gr.HTML("""
            <div style='text-align: center; margin-top: 30px; border-top: 1px solid #333; padding-top: 20px;'>
                <p style='font-family: monospace; font-size: 14px; color: #888; margin-bottom: 5px;'>
                    [ SYSTEM STATUS: <span style='color: #00FF00;'>ONLINE</span> ]
                </p>
                <p style='font-family: Arial, sans-serif; font-size: 20px; color: #FFFFFF; font-weight: bold; letter-spacing: 2px; text-shadow: 0 0 12px rgba(255,255,255,0.6);'>
                    POWERED BY CODEALPHA AI LABS
                </p>
                <p style='color: #00FF00; font-family: "Courier New", monospace; font-size: 14px; margin-top: 8px; font-weight: bold;'>
                    CORE ARCHITECTURE BY: MARYAM KHURSHID
                </p>
                <p style='color: #555; font-size: 12px; margin-top: 10px;'>Official Internship Task 2 | 2026 Edition</p>
            </div>
        """)

if __name__ == "__main__":
    demo.launch()