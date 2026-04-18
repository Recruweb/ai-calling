import gradio as gr
import sounddevice as sd
import numpy as np
import tempfile
import wave
from core.stt import transcribe
from core.llm import get_llm_response
from core.tts import speak

def record_audio(duration=5, samplerate=16000):
    print("Recording...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.float32)
    sd.wait()
    audio = audio.flatten()
    return audio, samplerate

def voice_chat():
    audio_np, sr = record_audio()
    user_text = transcribe(audio_np, sr)
    if not user_text.strip():
        return "Could not hear you. Please speak again."
    reply = get_llm_response(user_text, session_id="web_user")
    speak(reply)
    return reply

with gr.Blocks(title="AI Calling Assistant") as demo:
    gr.Markdown("# 📞 AI Voice Calling System")
    with gr.Row():
        btn = gr.Button("🎤 Start Conversation", variant="primary")
        output = gr.Textbox(label="Assistant Response", lines=4)
    btn.click(voice_chat, outputs=output)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=True, show_error=True)