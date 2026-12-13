
from ultralytics import YOLO
from pathlib import Path


class FireSmokeDetector:

    def __init__(self, model_path=None, confidence=0.40):

        if model_path is None:
            model_path = (
                Path(__file__).resolve().parents[1]
                / "models"
                / "best_v8.pt"
            )

        self.model = YOLO(str(model_path))
        self.confidence = confidence

        print("Fire and Smoke Detection Model Loaded")
        print("Available classes:", self.model.names)

    def detect_image(self, image_path, save=True):

        results = self.model.predict(
            source=image_path,
            conf=self.confidence,
            save=save,
            verbose=False
        )

        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                confidence = float(box.conf[0])

                print(
                    f"Detected: {class_name} "
                    f"| Confidence: {confidence:.2%}"
                )

        return results

    def detect_video(self, video_path, save=True):

        results = self.model.predict(
            source=video_path,
            conf=self.confidence,
            save=save,
            stream=True,
            verbose=False
        )

        for result in results:

            if result.boxes is None:
                continue

            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                confidence = float(box.conf[0])

                print(
                    f"Detected: {class_name} "
                    f"| Confidence: {confidence:.2%}"
                )
