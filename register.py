import cv2
import os

name = input("Enter student name: ")

folder = "known_faces"

if not os.path.exists(folder):
    os.makedirs(folder)

camera = cv2.VideoCapture(0)

print("Press SPACE to capture photo")
print("Press ESC to exit")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Camera not detected")
        break

    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)

    if key == 32:
        file_path = os.path.join(folder, name + ".jpg")
        cv2.imwrite(file_path, frame)
        print("Photo saved successfully!")
        break

    elif key == 27:
        break

camera.release()
cv2.destroyAllWindows()  