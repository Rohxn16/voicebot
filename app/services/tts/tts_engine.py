import torch
from kokoro import KModel, KPipeline
import os
import soundfile as sf

class AudioGenerator:

    def __init__(self):
        self.pipeline = KPipeline(lang_code='a')
        self.voice = 'af_heart'
        self.speed = 1.0
        self.audio_chunks = []
        self.freq = 24000

    def generate_audio(self, text:str):

        generator = self.pipeline(
                text,
                self.voice,
                self.speed
                )

        for i, (gs,ps,audio) in enumerate(generator):
            self.audio_chunks.extend(audio)
        sf.write('output.wav', self.audio_chunks, self.freq)
        print('audio generated')
