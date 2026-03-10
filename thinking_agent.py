from llama_cpp import Llama
import os
import sqlite3
import shutil
import sys

# --- 1. AI CONFIGURATION ---
# Using n_ctx=0 allows Llama-3 to auto-detect its own context limit
MODEL_FILE = "Meta-Llama-3-8B-Instruct-Q4_K_M.gguf" 

if not os.path.exists(MODEL_FILE):
    print(f"CRITICAL ERROR: {MODEL_FILE} not found in {os.getcwd()}")
    sys.exit(1)

print("--- System: Initializing Llama-3 Engine ---")
try:
    llm = Llama(
        model_path=MODEL_FILE, 
        n_ctx=2048, # Fixed context for stability on 8GB RAM laptops
        verbose=False,
        n_threads=4 # Uses 4 CPU cores for faster offline response
    )
except Exception as e:
    print(f"Failed to load model: {e}")
    sys.exit(1)

# --- 2. DATABASE SETUP ---
# Database stored locally to survive script restarts
conn = sqlite3.connect('ai_memory.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT)')
conn.commit()

# --- 3. REFINED FILE MANAGEMENT ---
def organize_folder(target_path):
    # Categories for the AI_OS File System
    extensions = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
        'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.json'],
        'Archives': ['.zip', '.rar', '.7z']
    }

    files_moved = 0
    # Scan files in the current directory
    for filename in os.listdir(target_path):
        # Prevent the AI from moving itself or its brain!
        if filename in ["thinking_agent.py", MODEL_FILE, "ai_memory.db"] or os.path.isdir(filename):
            continue
            
        file_ext = os.path.splitext(filename)[1].lower()
        
        for category, exts in extensions.items():
            if file_ext in exts:
                dest_dir = os.path.join(target_path, category)
                os.makedirs(dest_dir, exist_ok=True)
                try:
                    # shutil.move is safer for Windows/OneDrive environments
                    shutil.move(filename, os.path.join(dest_dir, filename))
                    files_moved += 1
                except PermissionError:
                    print(f"Skipping {filename}: File is open or locked by OneDrive.")
                break
    return f"Organized {files_moved} files into local AI_OS directory."

# --- 4. INTERFACE ---
print("\n" + "="*50)
print("   AI_OS NATIVE TERMINAL v1.2 (GTU MVP)")
print("   Ready for Offline Inference")
print("="*50)
print("Commands: /save [text], /recall, /organize, exit\n")

while True:
    user_input = input("AI_OS >> ").strip()
    
    if user_input.lower() in ['exit', 'quit']:
        print("Closing secure database connections...")
        conn.close()
        break

    if not user_input:
        continue

    # ROUTER: System Commands
    if user_input.lower() == "/organize":
        print("System: Scanning file system...")
        print(f"Result: {organize_folder('.')}\n")
        continue

    if user_input.lower().startswith("/save "):
        note = user_input[6:].strip()
        cursor.execute("INSERT INTO notes (content) VALUES (?)", (note,))
        conn.commit()
        print(f"System: Memory stored in SQLite.\n")
        continue

    if user_input.lower() == "/recall":
        cursor.execute("SELECT content FROM notes")
        notes = cursor.fetchall()
        print("\n--- Long-Term Memory ---")
        for n in notes: print(f"- {n[0]}")
        print("-" * 25 + "\n")
        continue

    # AI CHAT LOGIC
    cursor.execute("SELECT content FROM notes")
    all_memories = [row[0] for row in cursor.fetchall()]
    
    # Context Injection (The 'R' in RAG)
    system_prompt = "You are a helpful AI Operating System. "
    if all_memories:
        system_prompt += f"You remember these facts about the user: {', '.join(all_memories)}. "
    
    prompt = f"<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n\n{system_prompt}<|eot_id|><|start_header_id|>user<|end_header_id|>\n\n{user_input}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n\n"

    print("Thinking...", end="\r")
    response = llm(prompt, max_tokens=256, stop=["<|eot_id|>"], echo=False)
    answer = response["choices"][0]["text"]
    
    print(f"AI: {answer.strip()}\n")