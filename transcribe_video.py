from pathlib import Path
import subprocess
import sys

from faster_whisper import WhisperModel
import imageio_ffmpeg
import numpy as np


video_path = Path(sys.argv[1])
output_path = Path(sys.argv[2])

model = WhisperModel("small", device="cpu", compute_type="int8")
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
audio_bytes = subprocess.check_output(
    [
        ffmpeg,
        "-v",
        "error",
        "-i",
        str(video_path),
        "-f",
        "s16le",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-",
    ]
)
audio = np.frombuffer(audio_bytes, dtype=np.int16).astype(np.float32) / 32768.0
segments, info = model.transcribe(
    audio,
    language="zh",
    task="transcribe",
    beam_size=5,
    vad_filter=True,
    condition_on_previous_text=True,
)

lines = [
    f"# 视频转写\n",
    f"- 语言：{info.language}\n",
    f"- 时长：{info.duration:.2f} 秒\n",
    "\n## 逐段内容\n",
]
for segment in segments:
    start = segment.start
    end = segment.end
    text = segment.text.strip()
    if text:
        lines.append(f"- **{start:07.2f}s–{end:07.2f}s**：{text}\n")

output_path.write_text("\n".join(lines), encoding="utf-8")
print(output_path)
