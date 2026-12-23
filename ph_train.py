from ultralytics import YOLO
model=YOLO("yolov8n.pt")
model.train(data="phns.v2i.yolov8",epochs=10)