import cv2

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
face = cv2.imread("C:/Users/Sena/OneDrive/Desktop/projeler/proje3/assets/face.jpg")
face = cv2.resize(face, (0, 0), fx=0.25, fy=0.25)
gray_face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

for x, y, w, h in faces:
  print(f"Face detected: x={x}, y={y}, w={w}, h={h}")
  cv2.rectangle(face, (x, y), (x + w, y + h), (255, 0, 0), 2)

cv2.imshow("Frame", face)

b = cv2.waitKey(0)
if b == ord("q"):
  cv2.destroyAllWindows()