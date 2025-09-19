from fastapi import FastAPI, UploadFile
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
import logging
from src.api.asr_router import asr_router
import json

# 配置日志 
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='logs\info_disclosure_agent.log'
)
logger = logging.getLogger("info_disclosure_agent")

config_path = "config.json"
try:
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
        print("=====配置文件加载成功=====")
except Exception as e:
    print("=====配置文件加载失败=====")
project_cfg = config["project"]
server_cfg = config["server"]

# 初始化FastAPI应用
app = FastAPI(
    title=project_cfg.get("name", "语音转文字服务接口"),
    description=project_cfg.get("description", "基于SV模型的智能音频转文字服务"),
    version=project_cfg.get("version", "0.3.0")
)

# CORS中间件配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# 路由地址
app.include_router(asr_router, prefix="/api/asr")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=server_cfg.get("host", "0.0.0.0"),
        port=server_cfg.get("port", 16666),
        reload=False
    )