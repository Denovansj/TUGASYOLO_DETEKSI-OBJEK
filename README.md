Permasalah :
Dibutuhkan sistem Computer Vision yang mampu mendeteksi berbagai jenis objek dengan cepat menggunakan model AI.

Fitur :
1. Memuat model YOLOv8
2. Menggunakan model bawaan yolov8n.pt untuk melakukan deteksi objek.
   Mengakses Webcam
3. Menghubungkan program dengan kamera komputer.
4. Deteksi Objek Real-Time
5. Setiap frame dari webcam diproses menggunakan model YOLO.
6. Menampilkan Hasil Deteksi
7. Menampilkan objek beserta kotak pembatas (bounding box) dan nama kelas pada layar.
   Keluar Program
8. Program dapat dihentikan dengan menekan tombol Q.

Intalasi :
1. Install Python
2. Install Library
3. Download Model YOLO
4. Menjalankan Program

Cara Kerja :
1. Program mengimpor library OpenCV dan Ultralytics YOLO.
2. Model YOLOv8 Nano (yolov8n.pt) dimuat ke dalam memori.
3. Webcam diaktifkan menggunakan cv2.VideoCapture(0).
4. Kamera mengambil gambar (frame) secara terus-menerus.
5. Setiap frame dikirim ke model YOLO untuk dideteksi objeknya.
6. YOLO menghasilkan prediksi berupa nama objek, tingkat kepercayaan (confidence), dan koordinat bounding box.



