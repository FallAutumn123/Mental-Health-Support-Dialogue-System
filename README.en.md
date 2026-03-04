# Mental Health Support Dialogue System Based on GLM-4 Fine-tuning

This project is based on the [GLM-4-9B-Chat](https://huggingface.co/THUDM/glm-4-9b-chat) model and uses the [SoulChatCorpus](https://github.com/scutcyr/SoulChatCorpus) mental health counseling dataset for LoRA fine-tuning. It aims to build a mental health support assistant capable of multi-turn dialogue with empathy. The project includes complete data preprocessing, model fine-tuning, backend inference service, and a Web frontend interaction interface.

## 🎯 Project Introduction

- **Base Model**: GLM-4-9B-Chat
- **Dataset**: SoulChatCorpus (250k+ multi-turn mental health counseling dialogues)
- **Fine-tuning Method**: LoRA (Low-Rank Adaptation)
- **Backend Framework**: Python Tornado
- **Frontend Interface**: HTML/CSS/JS (Responsive Design)

## 📂 Directory Structure

```text
.
├── GLM-4/                  # GLM-4 related code repository
│   ├── basic_demo/         # Basic demo code
│   ├── composite_demo/     # Composite demo
│   ├── finetune_demo/      # Fine-tuning code (Core fine-tuning logic here)
│   │   ├── README_SoulChat.md # Detailed fine-tuning instructions
│   │   └── ...
│   └── ...
├── chatbot_html-master/    # Web Frontend Project
│   ├── chatJs/             # Frontend logic (including API configuration)
│   ├── index.html          # Frontend entry page
│   └── ...
├── chat-robot-glm4-9b.py   # Backend inference service entry (Tornado)
├── DataPreprocess.py       # Data preprocessing script
├── requirements.txt        # Project dependencies (Create yourself or refer to subdirectories)
└── README.md               # Project documentation (Chinese)
```

## 🚀 Quick Start

### 1. Environment Preparation

Please ensure Python 3.10+ and PyTorch are installed. It is recommended to use Anaconda to create a virtual environment.

```bash
# Create virtual environment
conda create -n soulchat python=3.10
conda activate soulchat

# Install core dependencies
pip install torch transformers peft tornado
# For other dependencies, refer to GLM-4/basic_demo/requirements.txt
pip install -r GLM-4/basic_demo/requirements.txt
```

### 2. Data Preparation and Fine-tuning

This project uses the SoulChatCorpus dataset.

1.  **Data Preprocessing**:
    Modify `input_path` in `DataPreprocess.py` to point to your downloaded `SoulChatCorpus-sft-multi-Turn.json` file path, then run the script to generate data in JSONL format.
    ```bash
    python DataPreprocess.py
    ```

2.  **Model Fine-tuning**:
    For detailed fine-tuning steps, please refer to [GLM-4/finetune_demo/README_SoulChat.md](GLM-4/finetune_demo/README_SoulChat.md).
    After fine-tuning is complete, you will obtain the LoRA weight files.

### 3. Running the Dialogue System

#### Step 1: Configure and Start Backend

1.  Open `chat-robot-glm4-9b.py`.
2.  Modify the `MODEL_PATH` environment variable or directly modify the default path in the code to point to your GLM-4-9B-Chat model weight directory (or the merged model directory after fine-tuning).
    ```python
    # Example modification
    MODEL_PATH = os.environ.get('MODEL_PATH', '/path/to/your/glm-4-9b-chat')
    ```
    *Note: If you are using LoRA weights, you need to uncomment the Adapter loading part in the code, or merge the LoRA weights into the base model first.*

3.  Start the backend service:
    ```bash
    python chat-robot-glm4-9b.py
    ```
    The service listens on port **6006** by default, and the API address is `http://localhost:6006/api/chatbot`.

#### Step 2: Configure and Start Frontend

1.  Open `chatbot_html-master/chatJs/chat.js`.
2.  Find the `url` variable in the `getMessage` function and change it to the local backend address:
    ```javascript
    // Before modification (might be a remote address)
    // var url = "https://u566244-aab5-3b9eecc2.westb.seetacloud.com:8443/api/chatbot";
    
    // Modify to local address
    var url = "http://localhost:6006/api/chatbot";
    ```
3.  Double-click to open `chatbot_html-master/index.html` to start the conversation.
    *It is recommended to use Chrome Developer Tools (F12) and switch to mobile mode (e.g., iPhone SE/12) for the best viewing experience.*

## 🛠️ FAQ

- **Backend fails to start**: Please check if there is enough VRAM to load the GLM-4-9B model (approx. 18GB+ VRAM required, less for quantized versions).
- **Frontend cannot send messages**:
    - Check if the backend service is running normally without errors.
    - Check if the URL in `chat.js` correctly points to the backend address.
    - Check the browser console (Console) for Cross-Origin (CORS) errors (the backend code is configured with CORS, so this usually shouldn't be an issue).

## 📜 License

This project follows the Apache-2.0 license. The copyright of the referenced code and datasets belongs to the original authors.

- GLM-4: https://github.com/THUDM/GLM-4
- SoulChatCorpus: https://github.com/scutcyr/SoulChatCorpus
