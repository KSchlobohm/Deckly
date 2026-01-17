"""
Generate placeholder sound files for testing.
Creates simple beep tones as WAV files.
"""

import struct
import wave
import math
import os
from pathlib import Path


def generate_tone(filename: str, frequency: int, duration: float = 0.5, volume: float = 0.5):
    """Generate a simple sine wave tone as a WAV file."""
    sample_rate = 44100
    num_samples = int(sample_rate * duration)
    
    # Generate samples
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        # Simple sine wave with fade in/out
        fade_samples = int(sample_rate * 0.05)  # 50ms fade
        if i < fade_samples:
            fade = i / fade_samples
        elif i > num_samples - fade_samples:
            fade = (num_samples - i) / fade_samples
        else:
            fade = 1.0
        
        value = math.sin(2 * math.pi * frequency * t) * volume * fade
        # Convert to 16-bit integer
        sample = int(value * 32767)
        samples.append(sample)
    
    # Write WAV file
    sounds_dir = Path(__file__).parent / "sounds"
    sounds_dir.mkdir(exist_ok=True)
    filepath = sounds_dir / filename
    
    with wave.open(str(filepath), 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes (16-bit)
        wav_file.setframerate(sample_rate)
        
        # Pack samples as little-endian signed shorts
        for sample in samples:
            wav_file.writeframes(struct.pack('<h', sample))
    
    print(f"Created: {filepath}")


def main():
    # Create distinct tones for each animal
    # Higher pitch = smaller animal (roughly)
    
    generate_tone("meow.wav", frequency=800, duration=0.3)   # Cat - high pitch
    generate_tone("bark.wav", frequency=300, duration=0.4)   # Dog - lower pitch  
    generate_tone("quack.wav", frequency=600, duration=0.2)  # Duck - medium-high, short
    generate_tone("moo.wav", frequency=150, duration=0.8)    # Cow - very low, long
    
    print("\nAll sound files created successfully!")


if __name__ == "__main__":
    main()
