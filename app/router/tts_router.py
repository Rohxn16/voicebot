from fastapi import APIRouter

from app.services.tts.tts_engine import AudioGenerator

router = APIRouter()
generator = AudioGenerator()

@router.post('/generate_voice')
def generate_audio(text:str):
    generator.generate_audio(text)

