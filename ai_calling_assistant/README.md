Bhai, **VS Code terminal mein hi kar deta hoon** – bilkul step by step.

## ✅ Pehle: VS Code khol aur project folder open kar
- `File > Open Folder` → apna `ai_calling_system` folder select kar.

## 📌 Step 1: Pehla terminal (Terminal-1) – `app.py` ke liye

1. **VS Code mein terminal khol:** `Terminal > New Terminal` (ya `Ctrl + `` `)
2. **Virtual environment activate kar:**
   ```bash
   python -m venv venv          # agar nahi banaya to
   venv\Scripts\activate        # Windows
   ```
   (Terminal line ke aage `(venv)` dikhna chahiye)
3. **Dependencies install kar (ek baar):**
   ```bash
   pip install gradio sounddevice openai-whisper groq elevenlabs python-dotenv numpy scipy
   ```
4. **`.env` file bana:** Explorer mein right-click → New File → naam `.env` → yeh daal:
   ```
   ELEVENLABS_API_KEY=cb3dbc15352f30e5581bc15ae73a6e14da7fe445f58d5a1650cd140dbb56e907
   GROQ_API_KEY=tu_apni_key_daal
   ```
5. **`app.py` run kar:**
   ```bash
   python app.py
   ```
   - Browser khulega `http://127.0.0.1:7860` – website ready.
   - **Ab is terminal ko mat band karo.**

---

## 📌 Step 2: Doosra terminal (Terminal-2) – `voice_cli.py` ke liye

1. **Naya terminal khol:** `Terminal > New Terminal` (ya `Ctrl + Shift + `` `)
2. **Virtual environment activate kar (dobara):**
   ```bash
   venv\Scripts\activate
   ```
3. **`voice_cli.py` run kar:**
   ```bash
   python voice_cli.py
   ```
   - Dikhega: `AI Calling Assistant (say 'exit' to quit) 🎤 Listening...`
   - Ab bolna shuru kar – 5 sec record karega, AI jawab dega (terminal mein likha + speaker se awaz).

---

## ⚠️ Agar koi error aaye:

| Error | Solution |
|-------|----------|
| `'venv' is not recognized` | Pehle `python -m venv venv` run kar |
| `ModuleNotFoundError` | Pehle terminal mein `pip install ...` kar |
| `FFmpeg not found` | [FFmpeg download](https://www.gyan.dev/ffmpeg/builds/) karke PATH mein add kar, VS Code restart kar |
| `sounddevice.PortAudioError` | Microphone busy hai – `app.py` wala terminal band kar, ya browser ki microphone permission revoke kar, phir try kar |
| `GROQ_API_KEY` missing | `.env` file sahi jagah hai? VS Code left side mein dikhna chahiye. Key sahi daal. |

---

## 🎯 Tune kya karna hai abhi:

1. Pehla terminal (already `app.py` chal raha hai) – **use mat kar**.
2. **Doosra terminal** khol (Ctrl+Shift+`) → `venv\Scripts\activate` → `python voice_cli.py`
3. Bolna shuru  kar doo.