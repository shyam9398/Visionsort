from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt")

    model.train(
        data="../dataset/data.yaml",
        epochs=50,
        imgsz=640,
        batch=8,
        project="trained_models",
        name="visionsort",
        device=0,
        workers=0
    )

if __name__ == "__main__":
    main()