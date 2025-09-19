from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess
import os

# ===== 1. 添加FFmpeg路径 =====
ffmpeg_path = r"D:\\software\\ffmpeg\\ffmpeg-2025-06-23-git-e6298e0759-essentials_build\\bin"  # 修正后的路径
os.environ["PATH"] += os.pathsep + ffmpeg_path

model = AutoModel(
    model="models\SenseVoiceSmall",  # 使用本地模型文件路径
    trust_remote_code=False,           # 使用 FunASR 内部集成的模型代码
    vad_model="models\speech_fsmn_vad_zh-cn-16k-common-pytorch",
    vad_kwargs={"max_single_segment_time": 30000},
    device="cpu",
)

res = model.generate(
    input="models\SenseVoiceSmall\ceshi\通知测试文件.m4a",  # 使用你的音频文件路径
    cache={},
    language="zn",
    use_itn=True,
    batch_size_s=60,
    merge_vad=True,
    merge_length_s=15,
)

text = rich_transcription_postprocess(res[0]["text"])
print(text)