# Serenity AI Music Lab 🎹
AI-Based Piano Music Generation using LSTM, Python and Streamlit

🚀 Live Demo
Try Serenity AI Music Lab here:
[Launch Serenity AI Music Lab](https://serenityaimusiclab-35kwvpz3tlzhzs9c9dwtye.streamlit.app/)

📓 Model Training Notebook
Explore the LSTM model training, MIDI processing and AI music-generation workflow in Google Colab.
[View Model Training Notebook](https://colab.research.google.com/drive/1X6AKM4CRSl61V5gtjIxtXjYT6opHnAHg?usp=sharing)

## Overview
Serenity AI Music Lab is an AI-powered music generation project that 
explores piano melody creation using a Long Short-Term Memory (LSTM) 
neural network. It combines MIDI data processing, deep learning, musical
arrangement and an interactive Streamlit web application.

## Key Features
- LSTM-based piano music generation.
- MIDI dataset processing using MAESTRO.
- Piano melody generation and arrangement.
- MIDI-to-WAV audio conversion.
- Interactive Streamlit dashboard.
- Audio playback and MIDI/WAV downloads.
- Multiple piano compositions.

## Technology Stack
- Programming: Python
- AI/ML:TensorFlow, Keras, LSTM
- Web Framework: Streamlit
- Music Processing: music21, MIDIUtil
- Audio Rendering: FluidSynth
- Environment: Google Colab

## Model Architecture
Embedding → LSTM (256) → Dropout → LSTM (256) → Dropout → Dense → Softmax

## Generated Compositions

| Composition | Mood | Tempo |
|---|---|---|
| Calm Piano Melody | Peaceful | 68 BPM |
| Dreamy Piano Melody | Dreamy | 60 BPM |

Available in WAV and MIDI formats.

## Project Structure
- `app.py` – Main Streamlit application.
- `Serenity_AI_Calm_Melody.wav` – Calm composition audio.
- `Serenity_AI_First_Melody.mid` – Calm composition MIDI.
- `Serenity_AI_Dreamy_Melody.wav` – Dreamy composition audio.
- `Serenity_AI_Dreamy_Melody.mid` – Dreamy composition MIDI.

## Run Locally

```bash
pip install streamlit
python -m streamlit run app.py
```

## Workflow
MAESTRO Dataset → MIDI Processing → LSTM Model → Note Generation → MIDI Composition → WAV Conversion → Streamlit Interface

Model training and music-generation experiments are performed in Google Colab.
Streamlit provides the interface for presenting and accessing the generated compositions.

## Future Scope
- Improved model training with larger datasets.
- Additional instruments and musical styles.
- Customizable musical keys and chord progressions.
- Integration of live music generation.

---

Project: Serenity AI Music Lab  
Domain: Artificial Intelligence | Deep Learning | Music Generation
