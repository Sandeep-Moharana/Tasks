from pydub import AudioSegment
import os

def sequential_compress(input_path, output_path, bitrates=["8k","16k","32k","64k"]):
    audio = AudioSegment.from_file(input_path)

    temp_path = input_path

    for i, br in enumerate(bitrates):
        temp_out = f"temp_{i}.mp3"

        audio.export(temp_out, format="mp3", bitrate=br)

        audio = AudioSegment.from_file(temp_out)

        temp_path = temp_out

    audio.export(output_path, format="mp3", bitrate=bitrates[-1])

    for i in range(len(bitrates)):
        try:
            os.remove(f"temp_{i}.mp3")
        except:
            pass

    return output_path

def direct_compress(input_path, output_path, bitrate="64k"):
    audio = AudioSegment.from_file(input_path)
    audio.export(output_path, format="mp3", bitrate=bitrate)
    return output_path

def get_size(path):
    return os.path.getsize(path) / 1024  # KB
    