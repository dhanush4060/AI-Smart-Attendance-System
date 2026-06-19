import face_recognition
import os
import pickle

known_encodings = []
known_names = []

image_folder = "images"

for file in os.listdir(image_folder):

    image_path = os.path.join(image_folder, file)

    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    if len(encodings) > 0:

        known_encodings.append(encodings[0])

        name = os.path.splitext(file)[0]

        known_names.append(name)

print("Training Completed")

data = {
    "encodings": known_encodings,
    "names": known_names
}

with open("model/encodings.pkl", "wb") as f:
    pickle.dump(data, f)