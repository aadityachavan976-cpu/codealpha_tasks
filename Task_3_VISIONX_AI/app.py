
import streamlit as st
import base64
import cv2
import numpy as np
import os
import threading

from PIL import Image
from datetime import datetime
from collections import Counter

# =========================================================
# WEBRTC IMPORTS — CLOUD ONLY
# =========================================================

if os.name != "nt":
    import av
    from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
else:
    av = None
    webrtc_streamer = None
    VideoProcessorBase = object

from config import (
    APP_TITLE,
    APP_SUBTITLE,
    CONFIDENCE_THRESHOLD,
    SUPPORTED_IMAGE_TYPES
)

from detection_engine import track_objects
from realtime_engine import RealTimeDetectionProcessor
from analytics import create_object_chart


# =========================================================
# SHARED CLOUD WEBCAM STATISTICS
# =========================================================

class SharedWebcamStats:

    def __init__(self):
        self.lock = threading.Lock()

        self.stats = {
            "total_frames": 0,
            "total_detections": 0,
            "unique_objects": 0,
            "object_counts": {}
        }

    def reset(self):
        with self.lock:
            self.stats = {
                "total_frames": 0,
                "total_detections": 0,
                "unique_objects": 0,
                "object_counts": {}
            }

    def update(self, new_stats):
        with self.lock:
            self.stats = {
                "total_frames": new_stats["total_frames"],
                "total_detections": new_stats["total_detections"],
                "unique_objects": new_stats["unique_objects"],
                "object_counts": new_stats["object_counts"].copy()
            }

    def get_snapshot(self):
        with self.lock:
            return {
                "total_frames": self.stats["total_frames"],
                "total_detections": self.stats["total_detections"],
                "unique_objects": self.stats["unique_objects"],
                "object_counts": self.stats["object_counts"].copy()
            }


# =========================================================
# WEBRTC BROWSER CAMERA PROCESSOR — CLOUD ONLY
# =========================================================

if os.name != "nt":

    class WebRTCVideoProcessor(VideoProcessorBase):

        def __init__(self, confidence=0.35, stats_store=None):

            self.processor = RealTimeDetectionProcessor(
                confidence=confidence
            )

            self.stats_store = stats_store

        def recv(self, frame):

            image = frame.to_ndarray(format="bgr24")

            annotated_frame, detections = (
                self.processor.process_frame(image)
            )

            if self.stats_store is not None:
                self.stats_store.update(
                    self.processor.get_statistics()
                )

            return av.VideoFrame.from_ndarray(
                annotated_frame,
                format="bgr24"
            )


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="VISIONX AI",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "last_detection_counts": [],
    "total_detections": 0,
    "processed_images": 0,
    "camera_running": False,
    "realtime_camera": None,
    "realtime_processor": None,
    "detection_history": [],
    "cloud_camera_running": False
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# Initialize cloud statistics after page configuration.
if "cloud_stats_store" not in st.session_state:
    st.session_state.cloud_stats_store = SharedWebcamStats()


# =========================================================
# WEBCAM HISTORY SAVING FUNCTION
# =========================================================

def save_webcam_session(stats, source="WEBCAM"):

    if not stats:
        return

    if stats.get("total_frames", 0) <= 0:
        return

    object_counts = stats.get("object_counts", {})

    objects = [
        name
        for name, count in object_counts.items()
        for _ in range(int(count))
    ]

    total_objects = int(
        stats.get("total_detections", len(objects))
    )

    st.session_state.detection_history.append({

        "type": source,

        "timestamp": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),

        "total_objects": total_objects,

        "objects": objects.copy(),

        "total_frames": stats.get("total_frames", 0)

    })

    st.session_state.last_detection_counts = objects.copy()

    st.session_state.total_detections += total_objects


# =========================================================
# BACKGROUND IMAGE
# =========================================================

BACKGROUND_PATH = "assets/visionx_background.png"

with open(BACKGROUND_PATH, "rb") as image_file:

    background_base64 = base64.b64encode(
        image_file.read()
    ).decode()


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

:root {
    --base: #080D18;
    --secondary: #19304A;
    --accent: #00D9FF;
    --text: #EAF4FF;
    --muted: #A0B0C5;
}

.stApp {
    background-color: #080D18;
    color: #EAF4FF;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 5rem;
}

header[data-testid="stHeader"] {
    background: rgba(8,13,24,0.95);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#111F32,#080D18);
    border-right: 1px solid rgba(0,217,255,0.20);
}

section[data-testid="stSidebar"] h3 {
    color: #00D9FF;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #DCEBFA;
}

section[data-testid="stSidebar"] a {
    border-radius: 12px;
    padding: 12px 14px;
    margin: 5px 0;
    border: 1px solid transparent;
    transition: all 0.25s ease;
}

section[data-testid="stSidebar"] a:hover {
    background: rgba(0,217,255,0.15);
    color: #00D9FF !important;
    transform: translateX(6px);
    border-color: rgba(0,217,255,0.35);
}

section[data-testid="stSidebar"] a[aria-current="page"] {
    background: rgba(0,217,255,0.16);
    border: 1px solid rgba(0,217,255,0.65);
    color: #00D9FF !important;
}

.hero {
    padding: 38px;
    border-radius: 20px;
    background:
        radial-gradient(circle at 90% 15%,
        rgba(0,217,255,0.12),transparent 32%),
        linear-gradient(120deg,#19304A,#101B2D 70%);
    border: 1px solid rgba(0,217,255,0.30);
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.25);
}

.hero-tag {
    color: #00D9FF;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    color: #FFFFFF;
    font-size: clamp(35px,5vw,58px);
    font-weight: 800;
    letter-spacing: 2px;
    margin: 15px 0 8px;
}

.hero-subtitle {
    color: #B8C9DC;
    font-size: 15px;
}

.hero-status {
    display: inline-block;
    margin-top: 20px;
    padding: 10px 15px;
    border-radius: 30px;
    color: #00D9FF;
    background: rgba(0,217,255,0.08);
    border: 1px solid rgba(0,217,255,0.25);
    font-size: 11px;
    font-weight: 800;
}

.section-heading {
    color: #F2F7FC;
    font-size: 22px;
    font-weight: 800;
    margin-top: 18px;
    letter-spacing: 1.4px;
    text-shadow: 0 0 12px rgba(0,217,255,0.18);
}

.section-caption {
    color: #A0B0C5;
    font-size: 13px;
    margin-bottom: 20px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#19304A,#0C1728);
    border: 1px solid rgba(0,217,255,0.30);
    border-radius: 16px;
    padding: 19px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(0,217,255,0.85);
    box-shadow: 0 0 20px rgba(0,217,255,0.20);
}

div.stButton > button {
    background: linear-gradient(135deg,#00D9FF,#008FB5);
    color: #06111D;
    border: 1px solid #00D9FF;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 800;
    letter-spacing: 0.7px;
    transition: all 0.25s ease;
}

div.stButton > button:hover {
    transform: translateY(-3px);
    background: linear-gradient(135deg,#75EBFF,#00D9FF);
}

[data-testid="stFileUploader"] {
    background: #111D2F;
    border: 1px dashed rgba(0,217,255,0.40);
    border-radius: 12px;
    padding: 12px;
}

div[data-testid="stExpander"] {
    background: linear-gradient(145deg,
        rgba(25,48,74,0.85),
        rgba(8,13,24,0.95));
    border: 1px solid rgba(0,217,255,0.25);
    border-radius: 14px;
}

div[data-testid="stPlotlyChart"] {
    background: #111D2F;
    border: 1px solid rgba(0,217,255,0.20);
    border-radius: 13px;
    padding: 8px;
}

.developer-signature {
    position: fixed;
    bottom: 12px;
    right: 18px;
    z-index: 9999;
    padding: 9px 16px;
    background: rgba(8,13,24,0.96);
    border: 1px solid #00D9FF;
    border-radius: 8px;
    color: #00D9FF;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.2px;
}

.footer {
    text-align: center;
    color: #91A3B9;
    font-size: 11px;
    letter-spacing: 1.3px;
    padding: 25px 0;
}

hr {
    border-color: rgba(0,217,255,0.15);
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# BACKGROUND IMAGE STYLING
# =========================================================

st.markdown("""
<style>

.stApp {
    background-image:
        linear-gradient(
            rgba(8,13,24,0.78),
            rgba(8,13,24,0.84)
        ),
        url("data:image/png;base64,BACKGROUND_BASE64") !important;

    background-size: cover !important;
    background-position: center center !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;
}

</style>
""".replace(
    "BACKGROUND_BASE64",
    background_base64
), unsafe_allow_html=True)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:18px 5px;">
        <div style="
            font-size:27px;
            font-weight:800;
            color:#00D9FF;">
            ◈ VISIONX
        </div>
        <div style="
            font-size:10px;
            letter-spacing:4px;
            color:#8196B5;">
            AI INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### NAVIGATION")

    st.markdown("""
    <a href="#overview" style="display:block;padding:10px;margin:6px 0;background:#19304A;border-radius:8px;color:#EAF5FF;text-decoration:none;">◈ OVERVIEW</a>
    <a href="#image-detection" style="display:block;padding:10px;margin:6px 0;background:#19304A;border-radius:8px;color:#EAF5FF;text-decoration:none;">▣ PHOTO ANALYTICS</a>
    <a href="#camera-detection" style="display:block;padding:10px;margin:6px 0;background:#19304A;border-radius:8px;color:#EAF5FF;text-decoration:none;">◉ LIVE WEBCAM</a>
    <a href="#analytics-center" style="display:block;padding:10px;margin:6px 0;background:#19304A;border-radius:8px;color:#EAF5FF;text-decoration:none;">▥ ANALYTICS CENTER</a>
    <a href="#settings" style="display:block;padding:10px;margin:6px 0;background:#19304A;border-radius:8px;color:#EAF5FF;text-decoration:none;">⚙ SETTINGS</a>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### SYSTEM CONTROL")

    confidence = st.slider(
        "Detection Confidence",
        min_value=0.10,
        max_value=0.90,
        value=float(CONFIDENCE_THRESHOLD),
        step=0.05
    )

    st.markdown("---")

    st.success("◉ SYSTEM OPERATIONAL")
    st.caption("YOLO ENGINE CONNECTED")
    st.caption("VISIONX AI • BUILD 2.0")


# =========================================================
# OVERVIEW
# =========================================================

st.markdown(
    '<div id="overview"></div>',
    unsafe_allow_html=True
)

st.html("""
<div class="hero">
    <div class="hero-tag">
        ADVANCED ARTIFICIAL INTELLIGENCE PLATFORM
    </div>

    <div class="hero-title">
        VISIONX AI
    </div>

    <div class="hero-subtitle">
        Next-Generation Object Detection & Tracking System
    </div>

    <div class="hero-status">
        ◉ NEURAL ENGINE ONLINE
        &nbsp; | &nbsp;
        COMPUTER VISION ACTIVE
    </div>
</div>
""")

st.markdown("### SYSTEM OVERVIEW")

c1, c2, c3 = st.columns(3)

c1.metric("SYSTEM STATUS", "ONLINE")
c2.metric("DETECTION ENGINE", "YOLO")
c3.metric(
    "TOTAL DETECTIONS",
    st.session_state.total_detections
)

st.markdown("---")


# =========================================================
# PHOTO ANALYTICS
# =========================================================

st.markdown(
    '<div id="image-detection"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">PHOTO ANALYTICS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Upload an image to detect and track objects.</div>',
    unsafe_allow_html=True
)

uploaded_image = st.file_uploader(
    "Upload Image",
    type=SUPPORTED_IMAGE_TYPES,
    key="image_upload"
)

if uploaded_image is not None:

    try:

        image = Image.open(uploaded_image).convert("RGB")

        frame = cv2.cvtColor(
            np.array(image),
            cv2.COLOR_RGB2BGR
        )

        left, right = st.columns(2)

        with left:

            st.markdown("#### ORIGINAL IMAGE")

            st.image(
                image,
                use_container_width=True
            )

        if st.button(
            "RUN PHOTO DETECTION",
            key="image_detect"
        ):

            with st.spinner(
                "VISIONX AI is analyzing the image..."
            ):

                result = track_objects(
                    frame,
                    persist=False,
                    confidence=confidence
                )

                annotated = cv2.cvtColor(
                    result.plot(),
                    cv2.COLOR_BGR2RGB
                )

                counts = []

                if result.boxes is not None:

                    for box in result.boxes:

                        class_id = int(
                            box.cls[0].item()
                        )

                        counts.append(
                            result.names[class_id]
                        )

                st.session_state.last_detection_counts = counts.copy()

                st.session_state.detection_history.append({

                    "type": "PHOTO",

                    "timestamp": datetime.now().strftime(
                        "%d-%m-%Y %H:%M:%S"
                    ),

                    "total_objects": len(counts),

                    "objects": counts.copy()

                })

                st.session_state.total_detections += len(counts)

                st.session_state.processed_images += 1

                with right:

                    st.markdown("#### DETECTION RESULT")

                    st.image(
                        annotated,
                        use_container_width=True
                    )

                a, b, c = st.columns(3)

                a.metric(
                    "OBJECTS DETECTED",
                    len(counts)
                )

                b.metric(
                    "UNIQUE CLASSES",
                    len(set(counts))
                )

                avg_conf = 0

                if result.boxes is not None and len(result.boxes) > 0:

                    avg_conf = (
                        float(result.boxes.conf.mean().item()) * 100
                    )

                c.metric(
                    "AVERAGE CONFIDENCE",
                    f"{avg_conf:.1f}%"
                )

                st.success("Photo detection completed.")

                if counts:

                    st.markdown("#### DETECTED OBJECTS")

                    for name in sorted(set(counts)):

                        st.write(
                            f"◈ {name.upper()} — {counts.count(name)}"
                        )

                else:

                    st.info("No objects detected.")

    except Exception as error:

        st.error(
            f"Photo detection failed: {error}"
        )

st.markdown("---")


# =========================================================
# LIVE WEBCAM DETECTION
# =========================================================

st.markdown(
    '<div id="camera-detection"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">LIVE WEBCAM INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Real-time object detection and tracking using your webcam.</div>',
    unsafe_allow_html=True
)


# =========================================================
# CLOUD BROWSER WEBCAM — WEBRTC
# =========================================================

if os.name != "nt":

    st.markdown("### BROWSER-BASED LIVE DETECTION")

    st.info(
        "Allow camera access when your browser asks."
    )

    camera_col1, camera_col2 = st.columns(2)

    with camera_col1:

        if st.button(
            "CAMERA ON",
            key="cloud_camera_on",
            use_container_width=True,
            disabled=st.session_state.cloud_camera_running
        ):

            st.session_state.cloud_stats_store.reset()

            st.session_state.cloud_camera_running = True

            st.rerun()

    with camera_col2:

        if st.button(
            "CAMERA OFF",
            key="cloud_camera_off",
            use_container_width=True,
            disabled=not st.session_state.cloud_camera_running
        ):

            final_stats = (
                st.session_state.cloud_stats_store.get_snapshot()
            )

            save_webcam_session(
                final_stats,
                source="WEBCAM"
            )

            st.session_state.cloud_camera_running = False

            st.rerun()

    # Capture the store on the Streamlit main thread.
    # The WebRTC worker must not access st.session_state.

    cloud_stats_store = st.session_state.cloud_stats_store

    webrtc_ctx = webrtc_streamer(
        key="visionx-browser-camera",

        video_processor_factory=lambda: WebRTCVideoProcessor(
            confidence=confidence,
            stats_store=cloud_stats_store
        ),

        desired_playing_state=st.session_state.cloud_camera_running,

        media_stream_constraints={
            "video": True,
            "audio": False
        },

        media_toggle_controls=False,

        rtc_configuration={
            "iceServers": [
                {
                    "urls": [
                        "stun:stun.l.google.com:19302"
                    ]
                }
            ]
        },

        async_processing=True
    )

    if webrtc_ctx.state.playing:

        st.success("LIVE CAMERA ACTIVE")

        st.caption(
            "VISIONX AI is processing browser camera frames "
            "using YOLO detection and object tracking."
        )

    else:

        st.info("Camera is currently OFF.")


# =========================================================
# LOCAL WINDOWS CAMERA — OPENCV
# =========================================================

if os.name == "nt":

    camera_col1, camera_col2 = st.columns(2)

    with camera_col1:

        if st.button(
            "CAMERA ON",
            key="camera_on",
            use_container_width=True,
            disabled=st.session_state.camera_running
        ):

            camera = cv2.VideoCapture(
                0,
                cv2.CAP_DSHOW
            )

            if camera.isOpened():

                camera.set(
                    cv2.CAP_PROP_FRAME_WIDTH,
                    640
                )

                camera.set(
                    cv2.CAP_PROP_FRAME_HEIGHT,
                    480
                )

                st.session_state.realtime_camera = camera

                st.session_state.realtime_processor = (
                    RealTimeDetectionProcessor(
                        confidence=confidence
                    )
                )

                st.session_state.camera_running = True

                st.rerun()

            else:

                camera.release()

                st.error(
                    "Unable to access webcam. Check camera permissions."
                )

    with camera_col2:

        if st.button(
            "CAMERA OFF",
            key="camera_off",
            use_container_width=True,
            disabled=not st.session_state.camera_running
        ):

            processor = st.session_state.realtime_processor

            if processor is not None:

                stats = processor.get_statistics()

                save_webcam_session(
                    stats,
                    source="WEBCAM"
                )

            if st.session_state.realtime_camera is not None:

                st.session_state.realtime_camera.release()

            st.session_state.realtime_camera = None

            st.session_state.realtime_processor = None

            st.session_state.camera_running = False

            st.rerun()

    if st.session_state.camera_running:

        st.success("LIVE CAMERA ACTIVE")

    else:

        st.info("Camera is currently OFF.")

    # LIVE CAMERA DISPLAY

    if st.session_state.camera_running:

        @st.fragment(run_every=0.15)
        def live_camera_feed():

            camera = st.session_state.realtime_camera

            processor = st.session_state.realtime_processor

            if not st.session_state.camera_running:
                return

            if camera is None or processor is None:

                st.warning("Camera is not available.")

                return

            success, frame = camera.read()

            if not success:

                st.warning("Unable to read camera frame.")

                return

            try:

                annotated_frame, tracking_data = (
                    processor.process_frame(frame)
                )

                display_frame = cv2.cvtColor(
                    annotated_frame,
                    cv2.COLOR_BGR2RGB
                )

                st.image(
                    display_frame,
                    caption="VISIONX AI - LIVE OBJECT DETECTION",
                    use_container_width=True
                )

                object_counts = {}

                for detection in tracking_data:

                    name = detection["class_name"]

                    object_counts[name] = (
                        object_counts.get(name, 0) + 1
                    )

                total_objects = len(tracking_data)

                metric1, metric2, metric3 = st.columns(3)

                metric1.metric(
                    "OBJECTS DETECTED",
                    total_objects
                )

                metric2.metric(
                    "OBJECT CLASSES",
                    len(object_counts)
                )

                metric3.metric(
                    "TOTAL FRAMES",
                    processor.total_frames
                )

                if object_counts:

                    st.markdown("#### LIVE OBJECT STATISTICS")

                    for name, count in object_counts.items():

                        st.write(
                            f"◈ {name.upper()} - {count}"
                        )

                else:

                    st.info(
                        "No objects currently detected."
                    )

            except Exception as error:

                st.error(
                    f"Live detection error: {error}"
                )

        live_camera_feed()


st.markdown("---")


# =========================================================
# DETECTION HISTORY
# =========================================================

st.markdown(
    '<div id="detection-history"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">DETECTION HISTORY</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Review your previous photo and webcam detection sessions.</div>',
    unsafe_allow_html=True
)

history = st.session_state.detection_history

if history:

    if st.button(
        "CLEAR DETECTION HISTORY",
        key="clear_detection_history"
    ):

        st.session_state.detection_history.clear()

        st.rerun()

    for index, record in enumerate(
        reversed(history),
        1
    ):

        with st.expander(
            f"{index}. {record['type']}  |  {record['timestamp']}"
        ):

            col1, col2 = st.columns(2)

            col1.metric(
                "TOTAL DETECTIONS",
                record["total_objects"]
            )

            col2.metric(
                "SESSION TYPE",
                record["type"]
            )

            object_summary = {}

            for name in record["objects"]:

                object_summary[name] = (
                    object_summary.get(name, 0) + 1
                )

            st.markdown("#### DETECTED OBJECTS")

            if object_summary:

                for name, count in sorted(
                    object_summary.items(),
                    key=lambda item: item[1],
                    reverse=True
                ):

                    st.write(
                        f"◈ {name.upper()} — {count}"
                    )

            else:

                st.info("No objects detected.")

else:

    st.info(
        "No detection history available. Run Photo Analytics "
        "or a Webcam session to create your first record."
    )

st.markdown("---")


# =========================================================
# ANALYTICS CENTER
# =========================================================

st.markdown(
    '<div id="analytics-center"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">ANALYTICS CENTER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Advanced overview of object detection performance.</div>',
    unsafe_allow_html=True
)

detections = st.session_state.last_detection_counts

if detections:

    object_counts = Counter(detections)

    total_objects = len(detections)

    unique_classes = len(object_counts)

    most_detected = max(
        object_counts,
        key=object_counts.get
    )

    highest_count = object_counts[most_detected]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "TOTAL OBJECTS",
        total_objects
    )

    col2.metric(
        "UNIQUE CLASSES",
        unique_classes
    )

    col3.metric(
        "TOP OBJECT",
        most_detected.upper()
    )

    col4.metric(
        "HIGHEST COUNT",
        highest_count
    )

    st.markdown("---")

    st.markdown("#### OBJECT DISTRIBUTION")

    chart = create_object_chart(detections)

    if chart is not None:

        chart.update_layout(
            title="DETECTED OBJECT CATEGORIES",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#EAF4FF"),
            title_font=dict(
                color="#00D9FF",
                size=18
            )
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

    st.markdown("---")

    st.markdown("#### DETECTION SUMMARY")

    for name, count in sorted(
        object_counts.items(),
        key=lambda item: item[1],
        reverse=True
    ):

        percentage = (
            count / total_objects
        ) * 100

        st.write(
            f"◈ {name.upper()} — {count} objects ({percentage:.1f}%)"
        )

        st.progress(
            count / total_objects
        )

else:

    st.info(
        "Run photo or webcam detection to generate analytics."
    )

st.markdown("---")


# =========================================================
# SETTINGS
# =========================================================

st.markdown(
    '<div id="settings"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">SYSTEM SETTINGS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Current application configuration.</div>',
    unsafe_allow_html=True
)

s1, s2, s3 = st.columns(3)

s1.metric(
    "CONFIDENCE THRESHOLD",
    f"{confidence:.2f}"
)

s2.metric(
    "IMAGE FORMATS",
    len(SUPPORTED_IMAGE_TYPES)
)

s3.metric(
    "PHOTOS PROCESSED",
    st.session_state.processed_images
)

st.write(
    "**Supported image formats:**",
    ", ".join(SUPPORTED_IMAGE_TYPES)
)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.html("""
<div class="footer">

    <div style="
        font-size:18px;
        color:#00DFFF;
        font-weight:800;
        margin-bottom:10px;">
        ◈ VISIONX AI
    </div>

    ADVANCED OBJECT DETECTION & TRACKING SYSTEM

    <br><br>

    POWERED BY YOLO • OPENCV • PYTHON

    <br><br>

    PHOTO ANALYTICS & LIVE WEBCAM DETECTION

</div>

<div class="developer-signature">
    DEVELOPED BY AADITYA CHAVAN
</div>
""")
