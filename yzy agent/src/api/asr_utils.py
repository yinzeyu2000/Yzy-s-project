import os
import tempfile
import shutil
from typing import List, Dict, Any
import logging
from .asr_model_manager import ASRModelManager
from fastapi import APIRouter, UploadFile
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess


logger = logging.getLogger("info_disclosure_agent")

def process_audios(logger, audio_files: List[UploadFile] = None) -> List[Dict[str, Any]]:
    """处理上传的音频文件并返回转录后的文本"""
    if not audio_files:
        return []
    try:
        # 加载 SenseVoiceSmall 模型
        model = AutoModel(
            model="models/SenseVoiceSmall",  # 使用本地模型文件路径
            trust_remote_code=False,           # 使用 FunASR 内部集成的模型代码
            vad_model="models\speech_fsmn_vad",
            vad_kwargs={"max_single_segment_time": 30000},
            device="cpu",
        )
    except Exception as e:
        logger.error(f"加载 SenseVoiceSmall 模型时出错: {str(e)}")
        return []
    
    audio_contents = []
    for audio_file in audio_files:
        try:
            # 保存上传的音频文件到临时文件
            with tempfile.NamedTemporaryFile(delete=False, suffix=".m4a") as tmp_file:
                shutil.copyfileobj(audio_file.file, tmp_file)
                tmp_file_path = tmp_file.name
            logger.info(f"音频文件已保存到临时文件: {tmp_file_path}")

            # 使用 SenseVoiceSmall 模型进行转录
            res = model.generate(
                input=tmp_file_path,
                cache={},
                language="zh",
                use_itn=True,
                batch_size_s=60,
                merge_vad=True,
                merge_length_s=15,
            )
            text = rich_transcription_postprocess(res[0]["text"])
            
            logger.info(f"音频转录完成，文本长度: {len(text)}")
            
            audio_contents.append({
                "file_name": audio_file.filename,
                "content": text,
                "type": "audio"
            })
            
            # 清理临时文件
            try:
                os.unlink(tmp_file_path)
            except Exception as e:
                logger.error(f"清理临时文件时出错: {str(e)}")
                
            print(f"{audio_file.filename}转录完成,文本长度: {len(text)}")
            print(f"{audio_file.filename}转录完成，内容为：{text}")
            
        except Exception as e:
            logger.error(f"处理音频文件 {audio_file.filename} 时出错: {str(e)}")
    
    return audio_contents