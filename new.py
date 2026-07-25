import cv2
import time
from attendence_system.face_verify import verify_face
from attendence_system.attendance import mark_attendance

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

last_check = 0
cooldown = 3  # seconds

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    cv2.imshow("AI Attendance System", frame)

    current_time = time.time()
    if current_time - last_check > cooldown:
        last_check = current_time

        name = verify_face(frame, "attendence_system/dataset")

        if name != "Unknown":
            mark_attendance(name, "ENTRY")
            print(f"✔ Attendance marked for {name}")

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
