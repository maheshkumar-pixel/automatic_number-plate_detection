import os
from django.conf import settings
from django.shortcuts import render
from .forms import VehicleImageForm
from .models import Vehicle
import easyocr
import re

def number_plate_search_view(request):
    vehicle = None
    plate_number = None

    if request.method == 'POST':
        form = VehicleImageForm(request.POST, request.FILES)
        if form.is_valid():
            # Save uploaded image temporarily
            plate_image = request.FILES['plate_image']

            # Ensure temp directory exists
            temp_dir = os.path.join(settings.MEDIA_ROOT, 'temp')
            os.makedirs(temp_dir, exist_ok=True)

            # Define full path for temp image
            temp_path = os.path.join(temp_dir, plate_image.name)

            # Save uploaded file to disk
            with open(temp_path, 'wb+') as temp_file:
                for chunk in plate_image.chunks():
                    temp_file.write(chunk)

            # OCR processing
            reader = easyocr.Reader(['en'])
            results = reader.readtext(temp_path)
            detected_text = ''.join([res[1] for res in results]).replace(" ", "").upper()

            # Fix common OCR misreads
            corrections = {'O': '0', 'I': '1', 'L': '4'}
            for wrong, right in corrections.items():
                detected_text = detected_text.replace(wrong, right)

            # Match valid number plate pattern
            matches = re.findall(r'[A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4}', detected_text)
            plate_number = matches[0] if matches else None

            if plate_number:
                try:
                    vehicle = Vehicle.objects.get(vehicle_number=plate_number)
                except Vehicle.DoesNotExist:
                    vehicle = None

            # Clean up the temp file
            if os.path.exists(temp_path):
                os.remove(temp_path)

            return render(request, 'vehicle_result.html', {
                'vehicle': vehicle,
                'plate_number': plate_number
            })

    else:
        form = VehicleImageForm()

    return render(request, 'vehicle_search.html', {'form': form})
