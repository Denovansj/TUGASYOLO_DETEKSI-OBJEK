
import cv2
from ultralytics import YOLO

# Memuat model YOLOv8 bawaan
model = YOLO("yolov8n.pt")

# Membuka webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera tidak dapat dibuka.")
    exit()

print("Tekan tombol Q untuk keluar.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Deteksi objek
    results = model(frame)

    # Menampilkan hasil deteksi
    annotated_frame = results[0].plot()

    cv2.imshow("YOLOv8 Object Detection", annotated_frame)

    # Keluar jika tombol Q ditekan
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()