import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY
def generate_image(prompt):
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"

    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"input": prompt}

    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        print(f"Request failed with status code {response.status_code}: {response.text}")
def post_process_image(image):
    enhancer = ImageEnhance.Brightness(image)
    bright_image = enhancer.enhance(1.2)
    enhancer = ImageEnhance.Contrast(bright_image)
    contrast_image = enhancer.enhance(1.3)
    softfocusimage = contrast_image.filter(ImageFilter.GaussianBlur(radius=2))
    return softfocusimage
def main():
    print("WELCOME TO THE POST-PROCESSING MAGIC WORKSHOP!")
    print("THIS PROGRAM GENERATES AN IMAGE FROM TEXT AND DOES THE POST PROCESSING FOR YOU")
    print("TYPE 'exit' TO QUIT")

    while True:
        user_input = input("Enter a prompt for the image generation: ")
        if user_input.lower() == 'exit':
            print("NOOOO-")
            break
        try:
            print("\nGenerating image...")
            image = generate_image(user_input)
            print("APPLYING POST-PROCESSING...")
            processed_image = post_process_image(image)
            processed_image.show()
            save = input("DO YOU WANT TO SAVE THIS IMAGE? (yes/no): ").strip().lower()
            if save == 'yes':
                file_name = input("Enter the file name (without extension): ")
                processed_image.save(f"{file_name}.png")
                print(f"Image saved as '{file_name}.png'")
            print("-" * 80 + "\n")
        except Exception as e:
            print(f"An error occurred: {e}")
if __name__ == "__main__":
    main()