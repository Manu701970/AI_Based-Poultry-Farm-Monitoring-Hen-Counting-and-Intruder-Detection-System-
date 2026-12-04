
import streamlit as st
import cv2
import tempfile
import os
import time

from pathlib import Path
from collections import Counter
from ultralytics import YOLO


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="PoultryAI | Smart Farm Monitoring",
    page_icon="🐔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# MODEL PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

HEN_MODEL_PATH = str(BASE_DIR / "hen_best.pt")
INTRUDER_MODEL_PATH = str(BASE_DIR / "yolov8n.pt")


# =====================================================
# SESSION STATE
# =====================================================

if "monitoring_result" not in st.session_state:
    st.session_state.monitoring_result = None


# =====================================================
# LOAD AI MODELS
# =====================================================

@st.cache_resource
def load_models():
    hen_model = YOLO(HEN_MODEL_PATH)
    intruder_model = YOLO(INTRUDER_MODEL_PATH)

    return hen_model, intruder_model


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #0b1220;
    --panel: #121d2e;
    --line: rgba(148, 163, 184, .16);
    --muted: #91a2b8;
    --text: #edf4ff;
    --accent: #45d6b5;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 85% 0%, rgba(42,125,160,.16), transparent 28%),
        radial-gradient(circle at 0% 20%, rgba(47,180,148,.10), transparent 25%),
        var(--bg);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(11,18,32,.85);
}

[data-testid="stSidebar"] {
    background: #0e1929;
    border-right: 1px solid var(--line);
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

p, label, .stMarkdown {
    color: #c4d1e2;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: #f4f8ff;
}

.brand span {
    color: var(--accent);
}

.eyebrow {
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: .72rem;
    font-weight: 700;
    margin-bottom: .45rem;
}

.hero {
    padding: 1.65rem 1.8rem;
    border: 1px solid var(--line);
    border-radius: 22px;
    background: linear-gradient(120deg, #182b3e, #111f30);
    margin-bottom: 1.35rem;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(1.8rem, 4vw, 2.65rem);
    line-height: 1.12;
    font-weight: 700;
    color: #f5f9ff;
    margin-bottom: .55rem;
}

.hero-copy {
    color: #aebed1;
    font-size: 1rem;
}

.pill {
    display: inline-block;
    padding: .32rem .72rem;
    border-radius: 999px;
    background: rgba(69,214,181,.12);
    border: 1px solid rgba(69,214,181,.28);
    color: #78e7cb;
    font-size: .75rem;
    font-weight: 700;
    margin-bottom: .9rem;
}

.metric-card {
    background: linear-gradient(145deg, #17263a, #111d2d);
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 1.05rem;
    min-height: 112px;
}

.metric-label {
    color: #9eb0c5;
    font-size: .82rem;
}

.metric-value {
    color: #f5f8ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.85rem;
    font-weight: 700;
}

.metric-icon {
    font-size: 1.15rem;
    float: right;
}

.section-card {
    background: rgba(18,29,46,.88);
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 1.15rem 1.25rem;
    min-height: 132px;
}

.section-card h3 {
    font-size: 1.08rem !important;
}

.section-card p {
    color: #9fb0c4;
    font-size: .9rem;
}

.small-muted {
    color: #8fa2b8;
    font-size: .84rem;
}

div.stButton > button {
    border-radius: 11px;
    border: 1px solid rgba(69,214,181,.4);
    background: linear-gradient(90deg, #20a98d, #2cc4a4);
    color: #061a19;
    font-weight: 700;
    padding: .62rem 1.15rem;
    min-height: 2.8rem;
}

div.stButton > button:hover {
    background: #62e2c2;
    color: #041513;
}

[data-testid="stFileUploader"] {
    background: rgba(23,36,56,.65);
    border: 1px dashed rgba(106,169,255,.45);
    border-radius: 15px;
    padding: .8rem;
}

div[data-testid="stProgress"] > div > div {
    background: var(--accent);
}

.stDownloadButton > button {
    border-radius: 10px;
    border: 1px solid rgba(106,169,255,.45);
    background: rgba(56,112,184,.18);
    color: #d9e9ff;
}

hr {
    border-color: var(--line);
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">Poultry<span>AI</span> 🐔</div>',
        unsafe_allow_html=True
    )

    st.caption("SMART FARM INTELLIGENCE")

    st.markdown("---")

    st.markdown("### Navigation")

    page = st.selectbox(
        "Choose a page",
        [
            "Dashboard",
            "Live Monitoring",
            "Analytics",
            "About Project"
        ]
    )

    st.markdown("---")

    st.markdown("**SYSTEM STATUS**")

    if (
        os.path.exists(HEN_MODEL_PATH)
        and os.path.exists(INTRUDER_MODEL_PATH)
    ):
        st.success("AI models available")
    else:
        st.error("Model file missing")

    st.markdown(
        '<p class="small-muted">Computer vision • Object tracking • Farm security</p>',
        unsafe_allow_html=True
    )


# =====================================================
# SHARED HEADER
# =====================================================

st.markdown(
    '<div class="eyebrow">INTELLIGENT FARM SURVEILLANCE</div>'
    '<div class="hero">'
    '<div class="pill">● AI MONITORING PLATFORM</div>'
    '<div class="hero-title">AI-Based Poultry Farm<br>Monitoring System</div>'
    '<div class="hero-copy">'
    'Automated hen counting and intruder detection powered by YOLO, ByteTrack and computer vision.'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    result = st.session_state.monitoring_result

    st.subheader("Farm overview")

    if result:

        metrics = [
            ("Estimated Hens", result["hens"], "🐔"),
            ("Unique Intruders", result["intruders"], "🚨"),
            ("Frames Processed", result["frames"], "🎞️"),
            ("Processing Time", f'{result["minutes"]:.2f} min', "⏱️")
        ]

    else:

        metrics = [
            ("Estimated Hens", "—", "🐔"),
            ("Unique Intruders", "—", "🚨"),
            ("Frames Processed", "—", "🎞️"),
            ("Processing Time", "—", "⏱️")
        ]

    cols = st.columns(4)

    for col, (label, value, emoji) in zip(cols, metrics):

        with col:

            st.markdown(
                f'<div class="metric-card">'
                f'<div class="metric-icon">{emoji}</div>'
                f'<div class="metric-label">{label}</div>'
                f'<div class="metric-value">{value}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown("")

    left, right = st.columns([1.25, 1])

    with left:

        st.markdown("### Monitoring workspace")

        st.markdown(
            '<div class="section-card">'
            '<h3>🐔 Hen tracking</h3>'
            '<p>Identify and track hens across video frames using the custom-trained YOLO model and ByteTrack IDs.</p>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown("")

        st.markdown(
            '<div class="section-card">'
            '<h3>🚨 Intruder detection</h3>'
            '<p>Detect selected COCO classes and highlight tracked detections with red bounding boxes and labels.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with right:

        st.markdown("### Quick start")

        st.markdown(
            '<div class="section-card">'
            '<h3>01 · Upload a video</h3>'
            '<p>Open Live Monitoring and choose an MP4, AVI, MOV or MKV farm video.</p><br>'
            '<h3>02 · Configure detection</h3>'
            '<p>Adjust confidence thresholds.</p><br>'
            '<h3>03 · Run analysis</h3>'
            '<p>Start monitoring, review the annotated video and download the result.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    st.info("Select Live Monitoring in the sidebar to process a poultry farm video.")


# =====================================================
# LIVE MONITORING
# =====================================================

elif page == "Live Monitoring":

    st.subheader("Live monitoring")

    st.caption(
        "Upload a farm video, tune confidence levels and run AI analysis."
    )

    # IMPORTANT:
    # Display uploader BEFORE checking or loading models.

    st.markdown("### 📁 Upload Poultry Farm Video")

    uploaded_file = st.file_uploader(
        "Choose your farm video",
        type=["mp4", "avi", "mov", "mkv"],
        accept_multiple_files=False,
        key="poultry_video_upload",
        max_upload_size=500,
        help="Supported formats: MP4, AVI, MOV and MKV. Maximum size: 500 MB."
    )

    if uploaded_file is not None:

        st.success(f"Video selected: {uploaded_file.name}")

        st.video(uploaded_file, alt=f"Preview of {uploaded_file.name}")

    else:

        st.info("Please upload a poultry farm video to start monitoring.")

    # Check model files AFTER displaying uploader.

    if not os.path.exists(HEN_MODEL_PATH):

        st.error(f"Hen model not found: {HEN_MODEL_PATH}")
        st.stop()

    if not os.path.exists(INTRUDER_MODEL_PATH):

        st.error(f"Intruder model not found: {INTRUDER_MODEL_PATH}")
        st.stop()

    # Load models.

    try:

        hen_model, intruder_model = load_models()

    except Exception as e:

        st.error(f"Model loading error: {e}")
        st.stop()

    st.success("Both AI models loaded successfully.")

    # Detection settings.

    with st.expander("Detection settings", expanded=True):

        setting_col1, setting_col2, setting_col3 = st.columns(3)

        with setting_col1:

            hen_conf = st.slider(
                "Hen confidence",
                0.10,
                0.90,
                0.35,
                0.05
            )

        with setting_col2:

            intruder_conf = st.slider(
                "Intruder confidence",
                0.30,
                0.90,
                0.55,
                0.05
            )

        with setting_col3:

            inference_size = st.selectbox(
                "Inference resolution",
                options=[320, 416],
                index=0,
                format_func=lambda size: (
                    f"{size}px ({'faster' if size == 320 else 'more detail'})"
                ),
                help="Lower resolution is faster but may miss smaller objects."
            )

    # Start monitoring.

    if uploaded_file is not None:

        if st.button(
            "▶ Start AI monitoring",
            type="primary",
            use_container_width=True
        ):

            input_video = None
            output_video = None
            cap = None
            writer = None

            try:

                # Save uploaded video temporarily.

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=Path(uploaded_file.name).suffix or ".mp4"
                ) as input_temp:

                    input_temp.write(uploaded_file.getbuffer())

                    input_video = input_temp.name

                # Open video.

                cap = cv2.VideoCapture(input_video)

                if not cap.isOpened():

                    raise RuntimeError("Could not open the uploaded video.")

                fps = cap.get(cv2.CAP_PROP_FPS)

                if fps <= 0:
                    fps = 25

                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

                total_frames = int(
                    cap.get(cv2.CAP_PROP_FRAME_COUNT)
                )

                if width <= 0 or height <= 0:
                    raise RuntimeError("Invalid video dimensions.")

                # Create output video.

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".mp4"
                ) as output_temp:

                    output_video = output_temp.name

                writer = cv2.VideoWriter(
                    output_video,
                    cv2.VideoWriter_fourcc(*"mp4v"),
                    fps,
                    (width, height)
                )

                if not writer.isOpened():

                    raise RuntimeError(
                        "Could not create the processed video. "
                        "Check video codec support on the server."
                    )

                # Processing interface.

                preview_col, info_col = st.columns([1.55, 1])

                with preview_col:

                    st.markdown("#### Processing preview")

                    video_placeholder = st.empty()

                with info_col:

                    st.markdown("#### Analysis status")

                    progress_bar = st.progress(0)

                    status_text = st.empty()

                    frame_metric = st.empty()

                # Tracking variables.

                max_visible_hens = 0

                unique_intruder_ids = set()

                frame_number = 0

                start_time = time.time()
                preview_interval = 10

                # COCO classes:
                # 0 = person
                # 15 = cat
                # 16 = dog

                intruder_classes = [0, 15, 16]

                # Process each frame.

                while True:

                    ret, frame = cap.read()

                    if not ret:
                        break

                    frame_number += 1

                    # ---------------------------------
                    # HEN DETECTION AND TRACKING
                    # ---------------------------------

                    hen_results = hen_model.track(
                        source=frame,
                        persist=True,
                        tracker="bytetrack.yaml",
                        conf=hen_conf,
                        imgsz=inference_size,
                        verbose=False
                    )

                    hen_result = hen_results[0]

                    annotated_frame = hen_result.plot()

                    if hen_result.boxes is not None:

                        hen_boxes = hen_result.boxes

                        current_hens = len(hen_boxes)
                        max_visible_hens = max(
                            max_visible_hens,
                            current_hens
                        )

                    else:
                        current_hens = 0

                    # ---------------------------------
                    # INTRUDER DETECTION AND TRACKING
                    # ---------------------------------

                    intruder_results = intruder_model.track(
                        source=frame,
                        persist=True,
                        tracker="bytetrack.yaml",
                        classes=intruder_classes,
                        conf=intruder_conf,
                        imgsz=inference_size,
                        verbose=False
                    )

                    intruder_result = intruder_results[0]

                    current_intruders = 0

                    if intruder_result.boxes is not None:

                        boxes = intruder_result.boxes

                        if boxes.id is not None:

                            ids = boxes.id.int().cpu().tolist()

                            class_ids = (
                                boxes.cls.int().cpu().tolist()
                            )

                            confidences = (
                                boxes.conf.cpu().tolist()
                            )

                            coordinates = (
                                boxes.xyxy.int().cpu().tolist()
                            )

                            current_intruders = len(ids)

                            for track_id, cls_id, confidence, xyxy in zip(
                                ids,
                                class_ids,
                                confidences,
                                coordinates
                            ):

                                class_name = intruder_model.names[
                                    int(cls_id)
                                ]

                                unique_intruder_ids.add(
                                    (class_name, int(track_id))
                                )

                                x1, y1, x2, y2 = xyxy

                                # Red bounding box.

                                cv2.rectangle(
                                    annotated_frame,
                                    (x1, y1),
                                    (x2, y2),
                                    (0, 0, 255),
                                    2
                                )

                                label = (
                                    f"INTRUDER {class_name} "
                                    f"ID:{track_id} {confidence:.2f}"
                                )

                                cv2.putText(
                                    annotated_frame,
                                    label,
                                    (x1, max(y1 - 10, 20)),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    0.55,
                                    (0, 0, 255),
                                    2
                                )

                    # ---------------------------------
                    # OVERLAY COUNTERS
                    # ---------------------------------

                    overlay_lines = [

                        (
                            f"Hens Visible: {current_hens}",
                            (20, 35),
                            (0, 255, 0)
                        ),

                        (
                            f"Peak Hens Visible: {max_visible_hens}",
                            (20, 70),
                            (0, 255, 255)
                        ),

                        (
                            f"Intruders Visible: {current_intruders}",
                            (20, 105),
                            (0, 0, 255)
                        ),

                        (
                            f"Unique Intruders: {len(unique_intruder_ids)}",
                            (20, 140),
                            (255, 255, 0)
                        )

                    ]

                    for text_line, position, color in overlay_lines:

                        cv2.putText(
                            annotated_frame,
                            text_line,
                            position,
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            color,
                            2
                        )

                    # ---------------------------------
                    # WRITE OUTPUT VIDEO
                    # ---------------------------------

                    writer.write(annotated_frame)

                    if frame_number == 1 or frame_number % preview_interval == 0:

                        rgb_frame = cv2.cvtColor(
                            annotated_frame,
                            cv2.COLOR_BGR2RGB
                        )

                        if rgb_frame.shape[1] > 720:
                            preview_height = max(
                                1,
                                round(
                                    rgb_frame.shape[0] * 720 / rgb_frame.shape[1]
                                )
                            )
                            rgb_frame = cv2.resize(
                                rgb_frame,
                                (720, preview_height),
                                interpolation=cv2.INTER_AREA
                            )

                        video_placeholder.image(
                            rgb_frame,
                            channels="RGB",
                            width="stretch",
                            alt="Current video frame with detection annotations"
                        )

                        if total_frames > 0:
                            progress_bar.progress(
                                min(frame_number / total_frames, 1.0)
                            )

                        status_text.markdown(
                            "**Status:** Processing video"
                        )

                        frame_metric.metric(
                            "Frames completed",
                            f"{frame_number:,} / {total_frames:,}"
                        )

                # ---------------------------------
                # PROCESSING COMPLETED
                # ---------------------------------

                processing_time = time.time() - start_time

                cap.release()
                cap = None

                writer.release()
                writer = None

                # Count intruder classes.

                intruder_summary = Counter(
                    class_name
                    for class_name, track_id in unique_intruder_ids
                )

                # Read processed video.

                with open(output_video, "rb") as output_file:

                    output_bytes = output_file.read()

                # Store results in session state.

                st.session_state.monitoring_result = {

                    "hens": max_visible_hens,

                    "intruders": len(unique_intruder_ids),

                    "frames": frame_number,

                    "minutes": processing_time / 60,

                    "intruder_summary": dict(intruder_summary),

                    "output_bytes": output_bytes

                }

                status_text.markdown(
                    "**Status:** Analysis completed"
                )

                progress_bar.progress(1.0)
                frame_metric.metric(
                    "Frames completed",
                    f"{frame_number:,} / {total_frames:,}"
                )

                st.success("AI monitoring completed successfully!")

            except Exception as e:

                st.error(f"Monitoring error: {e}")

            finally:

                if cap is not None:
                    cap.release()

                if writer is not None:
                    writer.release()

                for temp_path in (input_video, output_video):

                    if temp_path and os.path.exists(temp_path):

                        try:
                            os.remove(temp_path)

                        except OSError:
                            pass

    # ---------------------------------
    # DISPLAY MONITORING RESULTS
    # ---------------------------------

    result = st.session_state.monitoring_result

    if result:

        st.markdown("---")

        st.subheader("Monitoring results")

        c1, c2, c3, c4 = st.columns(4)

        result_metrics = [

            (c1, "Estimated Hens", result["hens"]),

            (c2, "Unique Intruders", result["intruders"]),

            (c3, "Frames Processed", f'{result["frames"]:,}'),

            (c4, "Processing Time", f'{result["minutes"]:.2f} min')

        ]

        for col, label, value in result_metrics:

            with col:
                st.metric(label, value)

        details_col1, details_col2 = st.columns(2)

        with details_col1:

            st.markdown("#### 🐔 Hen tracking")

            st.write(
                f'Estimated flock size: **{result["hens"]} hens** '
                "(maximum visible in one frame)."
            )

        with details_col2:

            st.markdown("#### 🚨 Intruder tracking")

            if result["intruder_summary"]:

                for class_name, count in result[
                    "intruder_summary"
                ].items():

                    st.write(
                        f"**{class_name.capitalize()}:** {count}"
                    )

            else:

                st.success("No tracked intruders detected.")

        st.download_button(
            "⬇ Download processed video",
            data=result["output_bytes"],
            file_name="poultry_monitoring_output.mp4",
            mime="video/mp4",
            key="download_processed_video"
        )

        st.caption(
            "The hen estimate uses the highest number detected in a "
            "single frame to avoid counting the same hen again when "
            "tracking IDs change. It may undercount if hens enter or "
            "leave the frame at different times."
        )


# =====================================================
# ANALYTICS
# =====================================================

elif page == "Analytics":

    st.subheader("Detection analytics")

    result = st.session_state.monitoring_result

    if not result:

        st.info(
            "No analysis is available yet. "
            "Run a video from Live Monitoring to populate analytics."
        )

    else:

        a, b, c = st.columns(3)

        a.metric("Estimated hens", result["hens"])

        b.metric("Unique intruders", result["intruders"])

        c.metric("Frames analysed", f'{result["frames"]:,}')

        if result["intruder_summary"]:

            st.markdown("#### Intruder class distribution")

            st.bar_chart(result["intruder_summary"])

        else:

            st.success(
                "No tracked intruders were detected in the latest analysis."
            )

        st.markdown("#### Hen count summary")

        st.write(
            f'**Maximum hens visible in one frame:** {result["hens"]}'
        )

        st.write(
            f'**Processing duration:** {result["minutes"]:.2f} minutes'
        )


# =====================================================
# ABOUT PROJECT
# =====================================================

elif page == "About Project":

    st.subheader("About the project")

    st.markdown(
        """
        This application demonstrates automated poultry farm
        video analysis using computer vision.

        A custom-trained YOLO model is used for hen detection
        and tracking, while a second YOLO model checks selected
        object classes for potential intruders.
        """
    )

    about1, about2 = st.columns(2)

    with about1:

        st.markdown(
            '<div class="section-card">'
            '<h3>🐔 Hen counting and tracking</h3>'
            '<p>Custom YOLO model with ByteTrack detections to estimate the maximum number of hens visible at once.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with about2:

        st.markdown(
            '<div class="section-card">'
            '<h3>🛡️ Intruder monitoring</h3>'
            '<p>YOLO COCO detections for person, cat and dog classes, with tracked detections highlighted in red.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    st.markdown("")

    st.markdown("**Technology stack**")

    st.write(
        "Python · Streamlit · Ultralytics YOLO · ByteTrack · OpenCV"
    )

    st.caption(
        "AI-assisted monitoring prototype. Results depend on "
        "video quality, model performance and tracking conditions."
    )
