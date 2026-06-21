import keras
import os

# Use an absolute path to be safe
# Replace 'YourUsername' with your actual PC username
file_path = os.path.expanduser("~/Downloads/skin-lesion-class.keras")

if os.path.exists(file_path):
    model = keras.models.load_model(file_path)
    model.summary()
else:
    print(f"Error: File not found at {file_path}")