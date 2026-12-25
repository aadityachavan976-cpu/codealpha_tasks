
from pathlib import Path
import streamlit as st
import json

# ==========================================
# SERENITY AI MUSIC LAB
# ==========================================

st.set_page_config(
    page_title="Serenity AI Music Lab",
    page_icon="🎹",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

# ==========================================
# COMPOSITION LIBRARY
# ==========================================

compositions = {
    "Calm Piano Melody": {
        "mood": "Peaceful",
        "tempo": "68 BPM",
        "duration": "73 seconds",
        "audio": BASE_DIR / "Serenity_AI_Calm_Melody.wav",
        "midi": BASE_DIR / "Serenity_AI_First_Melody.mid",
        "description": "A gentle and peaceful piano composition.",
        "chords": "C – Am – F – G"
    },
    "Dreamy Piano Melody": {
        "mood": "Dreamy",
        "tempo": "60 BPM",
        "duration": "60 seconds",
        "audio": BASE_DIR / "Serenity_AI_Dreamy_Melody.wav",
        "midi": BASE_DIR / "Serenity_AI_Dreamy_Melody.mid",
        "description": "A soft and dreamy piano composition.",
        "chords": "C – Am – F – G"
    }
}


# ==========================================
# PREMIUM COMPACT DARK THEME
# ==========================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, rgba(130, 70, 220, 0.25), transparent 38%),
        radial-gradient(ellipse at 90% 20%, rgba(35, 120, 210, 0.20), transparent 40%),
        linear-gradient(135deg, #080b18, #15152e, #090d1c) !important;
    background-attachment: fixed;
    color: #f5f3ff;
}

[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: transparent !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17142d, #101426);
    border-right: 1px solid #39315c;
}

[data-testid="stSidebar"] > div {
    padding-top: 1rem;
}

/* Slightly compact website layout */

.block-container {
    max-width: 1150px;
    padding-top: 1.1rem;
    padding-bottom: 2rem;
}

h1 {
    font-size: 2rem !important;
}

h2 {
    font-size: 1.55rem !important;
}

h3 {
    font-size: 1.2rem !important;
}

p, label {
    color: #ded9f0;
    font-size: 0.94rem;
}

/* Cards */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(35, 30, 65, 0.72);
    border: 1px solid rgba(167, 139, 250, 0.28);
    border-radius: 16px;
}

/* Metrics */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #302755, #192541);
    border: 1px solid #514477;
    border-radius: 14px;
    padding: 13px;
}

div[data-testid="stMetricLabel"] {
    color: #c9b9ef;
}

div[data-testid="stMetricValue"] {
    color: #d4baff;
}

/* Buttons */

.stDownloadButton button,
.stButton button {
    background: linear-gradient(100deg, #7552cf, #397fbe);
    color: white;
    border: 1px solid #9878ed;
    border-radius: 11px;
    min-height: 42px;
    font-weight: bold;
}

.stDownloadButton button:hover,
.stButton button:hover {
    border-color: #d1baff;
    color: white;
}

/* Sidebar navigation links */

.nav-link {
    display: block;
    text-decoration: none !important;
    color: #eee8ff !important;
    background: rgba(100, 80, 160, 0.16);
    border: 1px solid rgba(167, 139, 250, 0.18);
    border-radius: 10px;
    padding: 10px 12px;
    margin: 7px 0;
    font-size: 14px;
    transition: 0.2s ease;
}

.nav-link:hover {
    background: rgba(117, 82, 207, 0.40);
    border-color: #9878ed;
    color: white !important;
}

/* Section navigation targets */

.section-anchor {
    scroll-margin-top: 75px;
    height: 1px;
}

/* Music visualizer */

.wave-container {
    height: 100px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    background: linear-gradient(120deg, #17152f, #20274a);
    border: 1px solid #514477;
    border-radius: 16px;
    padding: 12px;
}

.wave-bar {
    width: 7px;
    border-radius: 10px;
    background: linear-gradient(to top, #7755d9, #58c7e8);
    animation: wave 1.1s ease-in-out infinite alternate;
}

@keyframes wave {
    from {
        transform: scaleY(0.35);
        opacity: 0.55;
    }
    to {
        transform: scaleY(1);
        opacity: 1;
    }
}

/* Dividers and footer */

hr {
    border-color: rgba(180, 160, 240, 0.25);
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🎹 SERENITY AI")
    st.caption("MUSIC GENERATION LAB")

    st.divider()

    st.subheader("🧭 Navigation")

    st.markdown("""
    <a class="nav-link" href="#dashboard">🏠 Dashboard</a>
    <a class="nav-link" href="#music-studio">🎼 Music Studio</a>
    <a class="nav-link" href="#ai-architecture">🧠 AI Architecture</a>
    <a class="nav-link" href="#my-compositions">📁 My Compositions</a>
    """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🌿 Project Details")
    st.caption("AI Music Generation")
    st.caption("LSTM Neural Network")
    st.caption("Peaceful Piano Style")

    st.divider()

    st.caption("Python • TensorFlow • Streamlit")


# ==========================================
# DASHBOARD
# ==========================================

st.markdown(
    '<div id="dashboard" class="section-anchor"></div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.caption("✦ WELCOME TO YOUR CREATIVE SPACE")

    st.title("🌌 Serenity AI Music Lab")

    st.write(
        "Where Artificial Intelligence meets the beauty "
        "of peaceful piano melodies."
    )

    st.caption("CREATE • EXPLORE • EXPERIENCE MUSIC")


st.divider()

st.subheader("✨ Music Dashboard")

st.write("Explore your AI-assisted piano compositions.")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🎵 Compositions", len(compositions), "Music library")

with c2:
    st.metric("🎹 Music Style", "Piano", "Soft melodies")

with c3:
    st.metric("🧠 AI Architecture", "LSTM", "Neural network")


# ==========================================
# MUSIC VISUALIZER
# ==========================================

st.divider()

st.subheader("〰️ Music Visualizer")

wave_heights = [
    25, 45, 65, 35, 80, 55, 95, 45, 70, 100,
    60, 35, 85, 50, 70, 40, 90, 55, 30, 65,
    45, 80, 35, 60, 95, 50, 30, 75, 45, 65
]

wave_html = '<div class="wave-container">'

for i, height in enumerate(wave_heights):
    wave_html += (
        f'<div class="wave-bar" '
        f'style="height:{height}px; '
        f'animation-delay:{i * 0.08}s;"></div>'
    )

wave_html += '</div>'

st.markdown(wave_html, unsafe_allow_html=True)

st.caption("♫ A visual representation of your piano compositions.")


# ==========================================
# MUSIC STUDIO
# ==========================================

st.markdown(
    '<div id="music-studio" class="section-anchor"></div>',
    unsafe_allow_html=True
)

st.divider()

st.header("🎼 AI Music Generation Studio")

st.write(
    "Customize your musical experience and prepare "
    "your next AI-generated piano composition."
)

with st.container(border=True):

    st.subheader("🎨 Customize Your Music")

    col1, col2 = st.columns(2)

    with col1:

        music_mood = st.selectbox(
            "Select Music Mood",
            ["Peaceful", "Dreamy", "Relaxing"]
        )

        tempo_value = st.slider(
            "Select Tempo (BPM)",
            min_value=50,
            max_value=100,
            value=68
        )

    with col2:

        melody_duration = st.selectbox(
            "Melody Length",
            [
                "Short (30 seconds)",
                "Medium (1 minute)",
                "Long (2 minutes)"
            ]
        )

        instrument_choice = st.selectbox(
            "Select Instrument",
            ["Piano"]
        )

    st.divider()

    st.write("### 🎹 Generation Settings")

    st.write(f"**Mood:** {music_mood}")
    st.write(f"**Tempo:** {tempo_value} BPM")
    st.write(f"**Duration:** {melody_duration}")
    st.write(f"**Instrument:** {instrument_choice}")

    if st.button(
        "✨ Prepare AI Music Generation",
        use_container_width=True
    ):

        duration_seconds = {
            "Short (30 seconds)": 30,
            "Medium (1 minute)": 60,
            "Long (2 minutes)": 120
        }

        st.session_state["generation_settings"] = {
            "mood": music_mood,
            "tempo": tempo_value,
            "duration": melody_duration,
            "duration_seconds": duration_seconds[melody_duration],
            "instrument": instrument_choice
        }

        st.success("Your generation settings are ready!")

    if "generation_settings" in st.session_state:

        settings_json = json.dumps(
            st.session_state["generation_settings"],
            indent=4
        )

        st.download_button(
            "⬇️ Download Generation Settings for Colab",
            data=settings_json,
            file_name="serenity_generation_settings.json",
            mime="application/json",
            use_container_width=True
        )

        st.info(
            "Upload this JSON file to your Google Colab notebook. "
            "The notebook uses these settings during music generation."
        )


# ==========================================
# IMPORT GENERATED COMPOSITION
# ==========================================

st.divider()

st.header("📤 Import Generated Composition")

st.write(
    "Upload another WAV and MIDI composition generated "
    "through your Google Colab notebook."
)

uploaded_audio = st.file_uploader(
    "Upload generated WAV audio",
    type=["wav"],
    key="generated_audio"
)

uploaded_midi = st.file_uploader(
    "Upload generated MIDI file",
    type=["mid", "midi"],
    key="generated_midi"
)

if uploaded_audio:
    st.success(f"Audio uploaded: {uploaded_audio.name}")

    st.subheader("🎧 Uploaded Audio Preview")

    st.audio(
        uploaded_audio.getvalue(),
        format="audio/wav"
    )

    st.download_button(
        "⬇️ Download Uploaded WAV",
        data=uploaded_audio.getvalue(),
        file_name=uploaded_audio.name,
        mime="audio/wav",
        key="uploaded_wav_download"
    )

if uploaded_midi:
    st.success(f"MIDI uploaded: {uploaded_midi.name}")

    st.download_button(
        "⬇️ Download Uploaded MIDI",
        data=uploaded_midi.getvalue(),
        file_name=uploaded_midi.name,
        mime="audio/midi",
        key="uploaded_midi_download"
    )


# ==========================================
# AI ARCHITECTURE
# ==========================================

st.markdown(
    '<div id="ai-architecture" class="section-anchor"></div>',
    unsafe_allow_html=True
)

st.divider()

st.header("🧠 Inside the AI Studio")

a, b = st.columns(2)

with a:

    with st.container(border=True):

        st.subheader("⚡ Neural Music Generation")

        st.write(
            "An LSTM neural network was trained on piano MIDI "
            "patterns to learn musical sequences and predict "
            "the next musical event."
        )

        st.caption("MODEL: LONG SHORT-TERM MEMORY")

with b:

    with st.container(border=True):

        st.subheader("🎼 Musical Arrangement")

        st.write(
            "The generated melodies were arranged with gentle "
            "chord progressions and slower piano tempos."
        )

        st.caption("STYLE: PEACEFUL & DREAMY PIANO")


st.divider()

st.subheader("🔬 Technologies Used")

technologies = [
    ("Python", "Main programming language."),
    ("TensorFlow", "Deep learning model development."),
    ("LSTM", "Learns sequential musical patterns."),
    ("MAESTRO Dataset", "Piano MIDI training dataset."),
    ("MIDI", "Stores musical note information."),
    ("FluidSynth", "Converts MIDI compositions into WAV audio."),
    ("Streamlit", "Creates the interactive web application.")
]

for technology, description in technologies:

    with st.container(border=True):

        st.markdown(f"**{technology}**")

        st.write(description)


st.divider()

st.subheader("🔄 Project Workflow")

workflow = [
    "1. Collect piano MIDI data from the MAESTRO dataset.",
    "2. Preprocess musical notes into sequences.",
    "3. Train the LSTM model using TensorFlow in Google Colab.",
    "4. Generate and arrange musical note sequences.",
    "5. Save the composition as a MIDI file.",
    "6. Convert MIDI into WAV audio using FluidSynth.",
    "7. Import and play the compositions in the Streamlit application."
]

for step in workflow:
    st.write(step)

st.info(
    "Model training and music generation are performed "
    "in Google Colab. Streamlit provides the interface "
    "for settings, playback and downloads."
)


# ==========================================
# MY COMPOSITIONS
# ==========================================

st.markdown(
    '<div id="my-compositions" class="section-anchor"></div>',
    unsafe_allow_html=True
)

st.divider()

st.header("📁 My Compositions")

st.write(
    "Listen to your music and download each composition "
    "in WAV audio or MIDI format."
)

for index, (name, details) in enumerate(compositions.items()):

    with st.container(border=True):

        st.subheader(
            ("🌿 " if index == 0 else "✨ ") + name
        )

        st.caption(
            f"{details['mood']} • {details['tempo']} • "
            f"{details['duration']}"
        )

        st.write(details["description"])

        audio_path = details["audio"]
        midi_path = details["midi"]

        audio_data = None
        midi_data = None

        if audio_path.exists():

            audio_data = audio_path.read_bytes()

            st.audio(
                audio_data,
                format="audio/wav"
            )

        else:

            st.error(f"WAV file not found: {audio_path.name}")

        if midi_path.exists():

            midi_data = midi_path.read_bytes()

        else:

            st.error(f"MIDI file not found: {midi_path.name}")

        st.write("🎹 **Instrument:** Piano")

        st.write(
            f"🎼 **Chord Progression:** {details['chords']}"
        )

        download1, download2 = st.columns(2)

        with download1:

            if audio_data:

                st.download_button(
                    "⬇️ Download WAV",
                    data=audio_data,
                    file_name=audio_path.name,
                    mime="audio/wav",
                    key=f"wav_{index}",
                    use_container_width=True
                )

        with download2:

            if midi_data:

                st.download_button(
                    "⬇️ Download MIDI",
                    data=midi_data,
                    file_name=midi_path.name,
                    mime="audio/midi",
                    key=f"midi_{index}",
                    use_container_width=True
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "✦ SERENITY AI MUSIC LAB | Created with Python, "
    "TensorFlow, LSTM and Streamlit ✦"
)
