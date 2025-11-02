import cv2
from pyzbar.pyzbar import decode

# Load the image
image_path = 'maxicode.png'  # Replace with your actual image path
img = cv2.imread(image_path)

# Decode the QR code
decoded_objects = decode(img)

# Print results
if decoded_objects:
    for obj in decoded_objects:
        print("Type:", obj.type)
        print("Data:", obj.data.decode('utf-8'))
else:
    print("No QR code detected or decoding failed.")
