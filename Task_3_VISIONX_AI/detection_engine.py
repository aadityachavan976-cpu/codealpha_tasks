
import threading

from ultralytics import YOLO
from config import DEFAULT_MODEL, CONFIDENCE_THRESHOLD, IOU_THRESHOLD

_tracker_model = None
_tracker_lock = threading.RLock()


def load_tracker():
    global _tracker_model

    with _tracker_lock:
        if _tracker_model is None:
            _tracker_model = YOLO(DEFAULT_MODEL)

        return _tracker_model


def track_objects(frame, persist=True, confidence=CONFIDENCE_THRESHOLD):
    with _tracker_lock:

        model = load_tracker()

        results = model.track(
            source=frame,
            persist=persist,
            conf=confidence,
            iou=IOU_THRESHOLD,
            tracker="bytetrack.yaml",
            verbose=False
        )

        return results[0]
