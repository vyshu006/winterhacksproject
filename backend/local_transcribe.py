
import json
from pathlib import Path
from faster_whisper import WhisperModel

# Load the model only once, even when multiple videos are processed.
model = None


def get_model():
    global model

    if model is None:
        print("Loading Hindi speech recognition model...")
        model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

    return model


def transcribe_video(video_path, output_dir="sample_data"):
    video_path = Path(video_path)
    output_dir = Path(output_dir)

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    output_dir.mkdir(parents=True, exist_ok=True)

    whisper_model = get_model()

    print(f"Transcribing: {video_path.name}")

    segments, info = whisper_model.transcribe(
        str(video_path),
        language="hi",
        task="transcribe",
        word_timestamps=True,
        vad_filter=False,
        beam_size=5,
        condition_on_previous_text=False
    )

    full_transcript = ""
    segments_data = []

    for segment in segments:
        start = segment.start
        end = segment.end
        text = segment.text.strip()

        full_transcript += text + " "

        segments_data.append({
            "start": round(start, 2),
            "end": round(end, 2),
            "text": text
        })

        print(f"[{start:.2f}s - {end:.2f}s] {text}")

    transcript_path = output_dir / "transcript.txt"
    segments_path = output_dir / "transcript_segments.json"

    with open(transcript_path, "w", encoding="utf-8") as file:
        file.write(full_transcript.strip())

    with open(segments_path, "w", encoding="utf-8") as file:
        json.dump(segments_data, file, ensure_ascii=False, indent=4)

    print("Transcription completed!")

    return {
        "transcript": full_transcript.strip(),
        "segments": segments_data,
        "language": info.language,
        "duration": info.duration
    }


if __name__ == "__main__":
    video_path = (
        "sample_data/vidssave.com Kimchi Recipe __ "
        "How to make kimchi __ Kimchi Hindi recipe 144P.mp4"
    )

    result = transcribe_video(video_path)

    print("\nTranscript saved successfully!")
    print(f"Detected language: {result['language']}")
    print(f"Duration: {result['duration']:.2f} seconds")
