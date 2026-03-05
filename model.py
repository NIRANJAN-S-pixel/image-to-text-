from transformers import pipeline

# load model
caption_pipeline = pipeline(
    "image-text-to-text",
    model="Salesforce/blip-image-captioning-base"
)

def generate_caption(image_path):
    result = caption_pipeline(image_path)
    return result[0]['generated_text']