import cv2
import os

def capture_faces(user_name):
    cam = cv2.VideoCapture(0)
    count = 0
    path = f"dataset/{user_name}"
    os.makedirs(path, exist_ok=True)

    while count < 20:
        ret, frame = cam.read()
        cv2.imshow("Register Face", frame)

        cv2.imwrite(f"{path}/{count}.jpg", frame)
        count += 1

        if cv2.waitKey(100) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
