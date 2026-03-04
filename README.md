# 基于 GLM-4 大模型微调的心理辅导系统 (Mental Health Support Dialogue System)

本项目基于 [GLM-4-9B-Chat](https://huggingface.co/THUDM/glm-4-9b-chat) 模型，使用 [SoulChatCorpus](https://github.com/scutcyr/SoulChatCorpus) 心理咨询数据集进行 LoRA 微调，旨在构建一个具备共情能力、能够进行多轮对话的心理咨询助手。项目包含完整的数据预处理、模型微调、后端推理服务以及 Web 前端交互界面。

## 🎯 项目简介

- **基座模型**: GLM-4-9B-Chat
- **数据集**: SoulChatCorpus (25万+条多轮心理咨询对话)
- **微调方法**: LoRA (Low-Rank Adaptation)
- **后端框架**: Python Tornado
- **前端界面**: HTML/CSS/JS (响应式设计)

## 📂 目录结构

```text
.
├── GLM-4/                  # GLM-4 相关代码库
│   ├── basic_demo/         # 基础演示代码
│   ├── composite_demo/     # 综合演示
│   ├── finetune_demo/      # 微调代码 (核心微调逻辑在此)
│   │   ├── README_SoulChat.md # 微调详细说明
│   │   └── ...
│   └── ...
├── chatbot_html-master/    # Web 前端项目
│   ├── chatJs/             # 前端逻辑 (含接口配置)
│   ├── index.html          # 前端入口页面
│   └── ...
├── chat-robot-glm4-9b.py   # 后端推理服务入口 (Tornado)
├── DataPreprocess.py       # 数据预处理脚本
├── requirements.txt        # 项目依赖 (需自行创建或参考子目录)
└── README.md               # 项目说明文档
```

## 🚀 快速开始

### 1. 环境准备

请确保已安装 Python 3.10+ 和 PyTorch。建议使用 Anaconda 创建虚拟环境。

```bash
# 创建虚拟环境
conda create -n soulchat python=3.10
conda activate soulchat

# 安装核心依赖
pip install torch transformers peft tornado
# 其他依赖可参考 GLM-4/basic_demo/requirements.txt
pip install -r GLM-4/basic_demo/requirements.txt
```

### 2. 数据准备与微调

本项目使用 SoulChatCorpus 数据集。

1.  **数据预处理**:
    修改 `DataPreprocess.py` 中的 `input_path` 指向你下载的 `SoulChatCorpus-sft-multi-Turn.json` 文件路径，然后运行脚本生成 JSONL 格式数据。
    ```bash
    python DataPreprocess.py
    ```

2.  **模型微调**:
    详细微调步骤请参考 [GLM-4/finetune_demo/README_SoulChat.md](GLM-4/finetune_demo/README_SoulChat.md)。
    微调完成后，你会得到 LoRA 权重文件。

### 3. 运行对话系统

#### 步骤一：配置并启动后端

1.  打开 `chat-robot-glm4-9b.py`。
2.  修改 `MODEL_PATH` 环境变量或直接修改代码中的默认路径，指向你的 GLM-4-9B-Chat 模型权重目录（或者是微调合并后的模型目录）。
    ```python
    # 示例修改
    MODEL_PATH = os.environ.get('MODEL_PATH', '/path/to/your/glm-4-9b-chat')
    ```
    *注意：如果你使用的是 LoRA 权重，需要在代码中取消加载 Adapter 的注释，或者先将 LoRA 权重合并到基座模型中。*

3.  启动后端服务：
    ```bash
    python chat-robot-glm4-9b.py
    ```
    服务默认监听端口 **6006**，接口地址为 `http://localhost:6006/api/chatbot`。

#### 步骤二：配置并启动前端

1.  打开 `chatbot_html-master/chatJs/chat.js`。
2.  找到 `getMessage` 函数中的 `url` 变量，将其修改为本地后端地址：
    ```javascript
    // 修改前可能为远程地址
    // var url = "https://u566244-aab5-3b9eecc2.westb.seetacloud.com:8443/api/chatbot";
    
    // 修改为本地地址
    var url = "http://localhost:6006/api/chatbot";
    ```
3.  双击打开 `chatbot_html-master/index.html` 即可开始对话。
    *建议使用 Chrome 浏览器的开发者工具 (F12) 切换到移动端模式 (如 iPhone SE/12) 以获得最佳浏览体验。*

## 🛠️ 常见问题

- **后端启动失败**: 请检查显存是否足够加载 GLM-4-9B 模型（约需 18GB+ 显存，量化版本需更少）。
- **前端无法发送消息**: 
    - 检查后端服务是否正常运行且未报错。
    - 检查 `chat.js` 中的 URL 是否正确指向了后端地址。
    - 检查浏览器控制台 (Console) 是否有跨域 (CORS) 错误（后端代码已配置 CORS，通常不会有问题）。

## 📜 许可证

本项目遵循 Apache-2.0 协议。引用代码及数据集版权归原作者所有。

- GLM-4: https://github.com/THUDM/GLM-4
- SoulChatCorpus: https://github.com/scutcyr/SoulChatCorpus
