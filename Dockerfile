# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# 拷贝依赖文件 & 安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝项目代码
COPY . .

CMD ["python", "demo.py"]