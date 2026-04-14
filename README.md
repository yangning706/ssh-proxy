# SSH 远程执行代理

一个简单的 Web 服务，通过 SSH 远程执行命令并在网页上显示结果。

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 修改配置
编辑 `config.py`，修改目标服务器信息：
```python
SSH_HOST = "你的服务器IP"
SSH_PORT = 22
SSH_USER = "用户名"
SSH_PASSWORD = "密码"
```

### 3. 启动服务
```bash
python main.py
```

### 4. 访问
打开浏览器访问 `http://localhost:8000`

## 部署选项

### 方案一：本地运行
直接在你的电脑上运行，适合临时使用。

### 方案二：云服务器部署
推荐平台（都有免费额度）：
- **Railway** (railway.app) - 推荐，免费额度足够
- **Render** (render.com)
- **Fly.io** (fly.io)

### 方案三：Docker 部署
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "main.py"]
```

```bash
docker build -t ssh-proxy .
docker run -p 8000:8000 ssh-proxy
```

## API 接口

除了网页，还可以通过 API 调用：

```bash
# GET 请求
curl "http://localhost:8000/api/execute?command=ls%20-la"

# 返回 JSON
{
  "success": true,
  "command": "ls -la",
  "stdout": "...",
  "stderr": "",
  "exit_code": 0
}
```

## 安全建议

⚠️ **生产环境请注意：**
1. 添加用户认证（登录/密码或 Token）
2. 使用 HTTPS
3. 限制可执行的命令（白名单）
4. 不要在代码里硬编码密码，使用环境变量

## 文件结构
```
ssh-proxy-service/
├── main.py              # 主服务
├── config.py            # 配置文件
├── requirements.txt     # 依赖
└── templates/
    ├── index.html       # 主页
    └── result.html      # 结果页
```
