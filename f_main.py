import face_recognition
import cv2
import numpy as np
from reader import reader  # Make sure reader.csv_read() returns list of dicts with 'name', 'roll', 'face_encodings' as numpy arrays


def cam_read():
    # Read known faces from CSV (assumed format: list of dicts with keys 'name', 'roll', 'face_encodings')
    rows = reader.csv_read()

    # Initialize webcam
    video_capture = cv2.VideoCapture(0)

    matched_roll = None  # To store last matched roll number (if needed)

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to capture frame from camera. Exiting...")
            break

        # Convert frame from BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect face locations and encodings in current frame
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        # Loop through all faces in the frame
        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matched = False

            # Check this face against all known encodings
            for row in rows:
                known_encoding = row['face_encodings']  # assumed already as numpy array

                if len(known_encoding) > 0:
                    # Compare with tolerance
                    result = face_recognition.compare_faces([known_encoding], face_encoding, tolerance=0.4)

                    if result[0]:
                        # Draw green rectangle and label with name
                        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                        cv2.putText(frame, row['name'], (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        matched_roll = row['roll']
                        matched = True
                        break  # Stop checking others once matched

            if not matched:
                # Draw red rectangle and "Not Matched" label
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
                cv2.putText(frame, "Not Matched", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Display the frame
        cv2.imshow("Face Recognition", frame)

        # Quit if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up
    video_capture.release()
    cv2.destroyAllWindows()

    return matched_roll  # optional return


# Optional: test run
if __name__ == "__main__":
    result = cam_read()
    if result:
        print(f"Matched Roll No: {result}")
    else:
        print("No match found.")
