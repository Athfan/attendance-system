from deepface import DeepFace
import cv2
import os

def verify_face(frame, dataset_path):
    try:
        # Save current frame
        cv2.imwrite("temp_face.jpg", frame)

        # Loop through dataset
        for person in os.listdir(dataset_path):
            person_dir = os.path.join(dataset_path, person)

            for img in os.listdir(person_dir):
                img_path = os.path.join(person_dir, img)

                result = DeepFace.verify(
                    img1_path="temp_face.jpg",
                    img2_path=img_path,
                    model_name="Facenet",
                    distance_metric="cosine",
                    enforce_detection=False
                )

                # Relaxed threshold for webcam
                if result["distance"] < 0.55:
                    return person

    except Exception as e:
        print("Face error:", e)

    return "Unknown"
