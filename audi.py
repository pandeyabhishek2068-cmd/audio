import random
import sys
import time
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import wave
import speech_recognition as sr



common = ["Hello", "Bruh", "WOW"]
rare = ["Get a life", "Niche", "lol"]
mythic = ["SIX SEVEN", "SIX ONE", "no reply"]

word = ""
rarity = ""


def spinner():
    global word, rarity

    percent = random.randint(1, 100)

    if percent <= 60:
        word = random.choice(common)
        rarity = "Common"
    elif percent <= 95:
        word = random.choice(rare)
        rarity = "Rare"
    else:
        word = random.choice(mythic)
        rarity = "MYTHIC"

    print(f"{word} | {rarity}")


spinner()
print("Rate your word!")


def record_audio(seconds=5):
    p = pyaudio.PyAudio()

    format = pyaudio.paInt16
    channels = 1
    rate = 16000
    chunk = 1024

    stream = p.open(
        format=format,
        channels=channels,
        rate=rate,
        input=True,
        frames_per_buffer=chunk
    )

    print("Recording...")
    frames = []

    for i in range(0, int(rate / chunk * seconds)):
        data = stream.read(chunk)
        frames.append(data)

    print("Done Recording.")

    stream.stop_stream()
    stream.close()
    p.terminate()

    return b"".join(frames), rate, p.get_sample_size(format)



def save_audio(data, rate, width, filename="audio.wav"):
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(width)
        wf.setframerate(rate)
        wf.writeframes(data)

    print(f"Saved audio → {filename}")



def transcribe_audio(data, rate):
    recognizer = sr.Recognizer()

    audio_data = sr.AudioData(data, rate, 2)

    try:
        text = recognizer.recognize_google(audio_data)
        print("Transcription:", text)
    except sr.UnknownValueError:
        text = "[Unrecognized Speech]"
        print("CANT READ")
    except sr.RequestError:
        text = "[API Error]"
        print("GOOGLE ERROR")

    with open("transcription.txt", "w") as f:
        f.write(text)

    print("Saved transcription → transcription.txt")


def show_waveform(data, rate):
    samples = np.frombuffer(data, dtype=np.int16)
    time_axis = np.linspace(0, len(samples) / rate, num=len(samples))

    plt.plot(time_axis, samples)
    plt.title("Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.tight_layout()
    plt.show()


def main():
    audio_data, rate, width = record_audio()

    save_audio(audio_data, rate, width)
    transcribe_audio(audio_data, rate)
    show_waveform(audio_data, rate)


if __name__ == "__main__":
    main()
