import streamlit as st
import os
from process_video import process_video

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Smart Attendance AI",
    page_icon="🎯",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: gray;
}

.metric-card {
    padding: 15px;
    border-radius: 10px;
    background-color: #f5f5f5;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown(
    '<div class="main-title">🎯 Smart Attendance & Crowd Analytics System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Crowd Monitoring using YOLOv8 + OpenCV</div>',
    unsafe_allow_html=True
)

st.markdown("---")

# =========================
# SIDEBAR
# =========================

st.sidebar.title("📌 Project Information")

st.sidebar.markdown("""
### Features

✅ Person Detection

✅ Crowd Counting

✅ Attendance Analytics

✅ Video Processing

✅ YOLOv8 Object Detection

✅ Download Processed Video
""")

# =========================
# PROJECT OVERVIEW
# =========================

st.subheader("🚀 Project Overview")

st.info(
    """
This AI system detects people in videos using YOLOv8,
counts crowd size, generates attendance analytics,
and produces a processed output video with bounding boxes.
"""
)

st.markdown("---")

# =========================
# VIDEO UPLOAD
# =========================

st.subheader("📤 Upload Video")

uploaded_file = st.file_uploader(
    "Upload MP4, AVI or MOV video",
    type=["mp4", "avi", "mov"]
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    st.video(uploaded_file)

    # Save uploaded file

    with open("uploaded_video.mp4", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.markdown("---")

    # =========================
    # ANALYZE BUTTON
    # =========================

    if st.button("🚀 Analyze Video"):

        with st.spinner("Running YOLOv8 Detection... Please wait ⏳"):

            result = process_video("uploaded_video.mp4")

        st.success("✅ Analysis Completed Successfully!")

        st.markdown("---")

        # =========================
        # ANALYTICS DASHBOARD
        # =========================

        st.subheader("📊 Analytics Dashboard")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "👥 Maximum People",
                result["max_people"]
            )

        with col2:
            st.metric(
                "📈 Average People",
                result["average_people"]
            )

        with col3:
            st.metric(
                "🎥 Frames Processed",
                result["frames_processed"]
            )

        st.markdown("---")

        # =========================
        # PROCESSED VIDEO
        # =========================

        st.subheader("🎥 Processed Output Video")

        video_path = result["output_video"]

        if os.path.exists(video_path):

            with open(video_path, "rb") as file:

                video_bytes = file.read()

            st.video(video_bytes)

            st.download_button(
                label="📥 Download Processed Video",
                data=video_bytes,
                file_name="processed_video.mp4",
                mime="video/mp4"
            )

        else:
            st.error("Processed video not found.")

# =========================
# TECH STACK
# =========================

st.markdown("---")

st.subheader("🛠️ Technology Stack")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.code("Python")

with c2:
    st.code("YOLOv8")

with c3:
    st.code("OpenCV")

with c4:
    st.code("Streamlit")

st.markdown("---")

st.success("✅ Smart Attendance AI System Ready")