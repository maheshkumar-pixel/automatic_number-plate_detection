import easyocr
import re

reader = easyocr.Reader(['en'])
image_path = r'D:\num_plateDetection\plate_detection\numplatedetect\numplate3.jpg'

results = reader.readtext(image_path)

detected_text = ''.join([res[1] for res in results]).replace(" ", "").upper()

print("Raw OCR Output:", detected_text)

# Fix common OCR misreads for number plates
# Customize this dictionary based on your observations
corrections = {
    
    
    'O': '0',
    'I': '1',
    'L': '4'
}

for wrong, right in corrections.items():
    detected_text = detected_text.replace(wrong, right)

print("Corrected OCR Text:", detected_text)

matches = re.findall(r'[A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4}', detected_text)

if matches:
    print(" Detected Plate Number:", matches[0])
    print('number plate scanned sucessfully!!')
else:
    print(" No valid number plate format found.")
