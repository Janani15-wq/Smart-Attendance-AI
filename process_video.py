from ultralytics import YOLO
import cv2
import os

def process_video(video_path):

    # Create output folder if not exists
    os.makedirs("output", exist_ok=True)

    # Load YOLO model
    model = YOLO("yolov8n.pt")

    # Open video
    cap = cv2.VideoCapture(video_path)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fps = int(cap.get(cv2.CAP_PROP_FPS))
    if fps <= 0:
        fps = 30

    output_path = "output/processed_video.mp4"

    # Output video writer
    out = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height)
    )

    max_people = 0
    total_people = 0
    frame_counter = 0

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        # Run YOLO silently
        results = model(frame, verbose=False)

        person_count = 0

        for box in results[0].boxes:
            if int(box.cls) == 0:   # Person class
                person_count += 1

        # Analytics
        max_people = max(max_people, person_count)
        total_people += person_count
        frame_counter += 1

        # Draw bounding boxes
        annotated_frame = results[0].plot()

        # Display people count
        cv2.putText(
            annotated_frame,
            f"People Count: {person_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        out.write(annotated_frame)

    cap.release()
    out.release()

    average_people = (
        total_people / frame_counter
        if frame_counter > 0 else 0
    )

    return {
        "max_people": max_people,
        "average_people": round(average_people, 2),
        "frames_processed": frame_counter,
        "output_video": output_path
    }