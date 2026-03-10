# 🧠 AI_OS Native Thinking Agent

A completely offline, privacy-first Artificial Intelligence Operating System MVP. Built natively using Python, Llama-3, and SQLite. 

This agent features persistent long-term memory, file system management, and local reasoning without relying on cloud APIs or internet connectivity.

## 🚀 Installation & Setup

To run this OS on your own machine, follow these steps exactly:

### 1. Prerequisites
* **Python:** You must have [Python 3.13](https://apps.microsoft.com/detail/9NCVDN91XZV7) installed (available via the Microsoft Store).
* **C++ Compilers:** If the installation fails later, ensure you have Visual Studio Build Tools installed with "Desktop development with C++" checked.

### 2. Install the Engine
Open your terminal or command prompt and run:
`pip install llama-cpp-python`

### 3. Download the "Brain"
Because the AI model is 5GB, it is not hosted on this GitHub repository. 
1. Download the specific Llama-3 model here: [Meta-Llama-3-8B-Instruct-Q4_K_M.gguf](https://huggingface.co/lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF/resolve/main/Meta-Llama-3-8B-Instruct-Q4_K_M.gguf)
2. Once downloaded, **move the `.gguf` file directly into this project folder** (right next to the python script).

---

## 💻 How to Use

Simply double-click the **`Run_AI_OS.bat`** file to boot the terminal.

### Available Commands:
* **Chat:** Just type naturally to talk to the AI.
* **`/save [your note]`**: Saves a permanent memory into the local SQLite database.
* **`/recall`**: Prints out everything the AI currently remembers about you.
* **`/organize`**: Scans the current folder and automatically sorts messy files into categorized sub-folders (Images, Documents, Code, etc.).
* **`exit`**: Safely shuts down the database and closes the OS.
