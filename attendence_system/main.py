import cv2
import time
from face_verify import verify_face
from attendance import mark_attendance

cap = cv2.VideoCapture(0)
last_seen = {}
display_text = "Scanning..."

while True:
    ret, frame = cap.read()
    if not ret:
        break

    name = verify_face(frame, "dataset")

    if name != "Unknown":
        current = time.time()

        if name not in last_seen or current - last_seen[name] > 20:
            status = mark_attendance(name)
            last_seen[name] = current
            display_text = f"{name} - {status}"
        else:
            display_text = f"{name} detected"
    else:
        display_text = "Unknown / No face"

    cv2.putText(frame, display_text,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    cv2.imshow("AI Attendance System", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
