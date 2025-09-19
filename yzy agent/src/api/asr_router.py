"""语音转文字实现"""
from fastapi import APIRouter, UploadFile, File
from typing import List
import logging
from fastapi import APIRouter, File, UploadFile, HTTPException
from typing import List
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from typing import List, Dict, Any
from src.api.asr_utils import process_audios

# 配置日志 日志添加上 logger
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='logs\info_disclosure_agent.log'
)
logger = logging.getLogger("info_disclosure_agent")


asr_router = APIRouter(tags=["语音转文字服务"])
# 语音转文字接口
@asr_router.post("/convert_asr")
def speech2text(
    audio_files: List[UploadFile] = File(None)
):
    """语音转文字接口"""
    try:
        audio_content = ""
        if audio_files:
            file_contents = process_audios(logger,audio_files)
            if file_contents:
                for file_info in file_contents:
                    audio_content += f"\n\n音频文件: {file_info['file_name']}\n{file_info['content']}"
        else:
            return {"transcription": "1"}
        return {"transcription": audio_content}
    except Exception as e:
        error_msg = f"处理语音转文字请求时出错: {str(e)}"
        logger.error(error_msg)
        raise HTTPException(status_code=500, detail=error_msg)

@asr_router.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }