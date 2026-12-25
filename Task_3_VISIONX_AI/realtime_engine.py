
import cv2

from detection_engine import track_objects


class RealTimeDetectionProcessor:
    """
    Handles real-time object detection and tracking.
    """

    def __init__(self, confidence=0.35):
        self.confidence = confidence
        self.total_frames = 0
        self.total_detections = 0
        self.detected_objects = {}

    def process_frame(self, frame):
        """
        Process one camera frame and return annotated output.
        """

        if frame is None:
            return None, []

        result = track_objects(
            frame,
            persist=True,
            confidence=self.confidence
        )

        annotated_frame = result.plot()
        frame_detections = []

        if result.boxes is not None:
            for index, box in enumerate(result.boxes):

                class_id = int(box.cls[0].item())
                confidence_score = float(box.conf[0].item())

                class_name = result.names[class_id]

                track_id = None

                if result.boxes.id is not None:
                    track_id = int(result.boxes.id[index].item())

                detection = {
                    "class_id": class_id,
                    "class_name": class_name,
                    "confidence": confidence_score,
                    "track_id": track_id
                }

                frame_detections.append(detection)

                self.detected_objects[class_name] = (
                    self.detected_objects.get(class_name, 0) + 1
                )

        self.total_frames += 1
        self.total_detections += len(frame_detections)

        return annotated_frame, frame_detections

    def get_statistics(self):
        """
        Return real-time detection statistics.
        """

        return {
            "total_frames": self.total_frames,
            "total_detections": self.total_detections,
            "unique_objects": len(self.detected_objects),
            "object_counts": self.detected_objects.copy()
        }

    def reset(self):
        """
        Reset real-time statistics.
        """

        self.total_frames = 0
        self.total_detections = 0
        self.detected_objects.clear()
