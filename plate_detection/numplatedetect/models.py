from django.db import models
import easyocr
import re

class Vehicle(models.Model):
    MODEL_CHOICES = [
        ('SUV', 'SUV'),
        ('Sedan', 'Sedan'),
        ('Hatchback', 'Hatchback'),
        ('Bike', 'Bike'),
        ('Truck', 'Truck'),
    ]

    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Electric', 'Electric'),
        ('Hybrid', 'Hybrid'),
    ]

    OWNER_TYPE_CHOICES = [
        ('Individual', 'Individual'),
        ('Company', 'Company'),
    ]

    VEHICLE_TYPE_CHOICES = [
        ('Commercial', 'Commercial'),
        ('Personal', 'Personal'),
    ]

    WHEELER_CHOICES = [
        ('2', '2 Wheeler'),
        ('4', '4 Wheeler'),
    ]

    model = models.CharField(max_length=50, choices=MODEL_CHOICES)
    plate_image = models.ImageField(upload_to='uploads/', blank=True, null=True)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    variant = models.CharField(max_length=50)
    owner = models.CharField(max_length=100)
    owner_type = models.CharField(max_length=20, choices=OWNER_TYPE_CHOICES)
    rc_number = models.CharField(max_length=20, unique=True)
    vehicle_number = models.CharField(max_length=20, unique=True, blank=True)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES)
    wheelers = models.CharField(max_length=2, choices=WHEELER_CHOICES)
    engine_number = models.CharField(max_length=50)
    contact_number = models.CharField(max_length=15)
    year_of_registration = models.PositiveIntegerField()
    rto_office = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.rc_number} - {self.owner}"

    def save(self, *args, **kwargs):
        is_new = self._state.adding

        super().save(*args, **kwargs)

        if is_new and self.plate_image:
            image_path = self.plate_image.path
            extracted_text = self.extract_number_plate(image_path)

            if extracted_text:
                self.vehicle_number = extracted_text
                super().save(update_fields=['vehicle_number'])

    def extract_number_plate(self, image_path):
        try:
            reader = easyocr.Reader(['en'])
            results = reader.readtext(image_path)

            detected_text = ''.join([res[1] for res in results]).replace(" ", "").upper()

            # Fix common OCR misreads
            corrections = {
                'O': '0',
                'I': '1',
                'L': '4'
            }
            for wrong, right in corrections.items():
                detected_text = detected_text.replace(wrong, right)

            pattern = re.findall(r'[A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4}', detected_text)
            return pattern[0] if pattern else detected_text
        except Exception as e:
            print("EasyOCR error:", e)
            return None

    def clean(self):
        if self.vehicle_number and not re.match(r'^[A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4}$', self.vehicle_number):
            from django.core.exceptions import ValidationError
            raise ValidationError('Invalid vehicle number format.')
