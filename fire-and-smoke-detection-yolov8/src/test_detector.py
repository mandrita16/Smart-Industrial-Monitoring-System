
from detector import FireSmokeDetector


def main():

    detector = FireSmokeDetector(confidence=0.40)

    video_path = (
        r"C:\Users\ASUS\Downloads"
        r"\Fire-and-Smoke-detection\test_data\fire1.mp4"
    )

    print("\nStarting Fire and Smoke Detection...\n")

    detector.detect_video(video_path)

    print("\nDetection completed.")


if __name__ == "__main__":
    main()
