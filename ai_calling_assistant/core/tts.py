from elevenlabs.client import ElevenLabs
import pygame
import io
from config import ELEVENLABS_API_KEY

client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

def speak(text: str):
    """Generate and play speech using ElevenLabs API"""
    try:
        audio = client.generate(text=text, voice="Rachel")
        
        # Convert generator to bytes
        audio_bytes = b"".join(audio)
        
        # Play audio using pygame
        pygame.mixer.init()
        sound = pygame.mixer.Sound(io.BytesIO(audio_bytes))
        sound.play()
        pygame.time.wait(int(sound.get_length() * 1000))
    except Exception as e:
        print(f"⚠ TTS Error: {str(e)[:100]} (continuing without audio)")