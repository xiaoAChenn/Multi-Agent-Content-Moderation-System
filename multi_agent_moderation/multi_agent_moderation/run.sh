#!/bin/bash
echo "启动 FastAPI 服务..."
uvicorn backend.main:app --reload
