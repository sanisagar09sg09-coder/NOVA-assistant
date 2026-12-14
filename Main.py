# NOVA Assistant Core Setup & Execution Bundle
# Run this script to generate all assets and spin up the server in any Google Colab environment.

import os
import http.server
import socketserver
import threading
import json
import portpicker
from google import genai
from google.genai import types
# 1. Recreate index.html
html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NOVA — Personal Desktop Assistant</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="app-shell">
        <header class="topbar">
            <div class="brand">
                <span class="status-dot pulsing"></span>
                <span class="brand-title">NOVA // CORE v2.5</span>
            </div>
            <div class="system-indicators">
                <span class="indicator">MEM: 24%</span>
                <span class="indicator">CPU: 12%</span>
                <span class="indicator" id="clock">00:00:00 AM</span>
            </div>
        </header>

        <main class="main-container">
            <section class="left-panel">
                <div class="panel-header">[ SYSTEM CORE ]</div>
                <div class="core-wrapper">
                    <div class="orb-container">
                        <div class="orb-ring ring-1"></div>
                        <div class="orb-ring ring-2"></div>
                        <div class="orb-ring ring-3"></div>
                        <div class="core-orb" id="assistantOrb"></div>
                    </div>
                </div>
                <div class="system-status-log">
                    <div class="log-line">⚡ STABLE CONNECTION ESTABLISHED</div>
                    <div class="log-line">🔊 AUDIO DECK READIED</div>
                    <div class="log-line">🤖 CORE INTELLECT ONLINE</div>
                </div>
            </section>

            <section class="right-panel">
                <div class="panel-header">[ COMM-LINK ]</div>
                <div class="chat-terminal" id="chatTerminal">
                    <div class="message system-msg">
                        <strong>[SYSTEM]:</strong> Hello! Main aapki help ke liye active hoon. Ask me anything!
                    </div>
                </div>
                <div class="terminal-input-bar">
                    <input type="text" id="userInput" placeholder="Enter query or command..." autocomplete="off">
                    <button id="sendBtn">RUN</button>
                </div>
            </section>
        </main>

        <footer class="statusbar">
            <span>SECURE SYSTEM BRIDGE // ENCRYPTED LOCALHOST LINK</span>
            <span>WHITNEY CONFIGURATION</span>
        </footer>
    </div>
    <script src="app.js"></script>
</body>
</html>"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)
print("✔ index.html successfully generated!")

# 2. Recreate styles.css
css_code = """:root {
    --bg: #050914;
    --panel-bg: rgba(9, 19, 37, 0.45);
    --cyan: #00f0ff;
    --cyan-dim: rgba(0, 240, 255, 0.15);
    --magenta: #ff007f;
    --text: #c0caf5;
    --line: rgba(56, 117, 184, 0.15);
    --mono: 'Courier New', Courier, monospace;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body, html {
    background-color: var(--bg);
    color: var(--text);
    font-family: var(--mono);
    overflow: hidden;
    height: 100vh;
    width: 100vw;
}

.app-shell {
    position: relative;
    height: 100vh;
    width: 100vw;
    display: flex;
    flex-direction: column;
    border: 1px solid var(--line);
}

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 20px;
    border-bottom: 1px solid var(--line);
    background: rgba(5, 9, 20, 0.85);
}

.brand {
    display: flex;
    align-items: center;
    gap: 10px;
}

.status-dot {
    width: 8px;
    height: 8px;
    background-color: var(--cyan);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--cyan);
}

.pulsing {
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% { opacity: 0.3; }
    50% { opacity: 1; }
    100% { opacity: 0.3; }
}

.brand-title {
    color: var(--cyan);
    font-weight: bold;
    letter-spacing: 2px;
}

.system-indicators {
    display: flex;
    gap: 15px;
    font-size: 12px;
    color: rgba(0, 240, 255, 0.7);
}

.main-container {
    flex: 1;
    display: flex;
    overflow: hidden;
}

.left-panel {
    width: 35%;
    border-right: 1px solid var(--line);
    background: var(--panel-bg);
    display: flex;
    flex-direction: column;
}

.right-panel {
    width: 65%;
    background: var(--panel-bg);
    display: flex;
    flex-direction: column;
}

.panel-header {
    padding: 8px 15px;
    border-bottom: 1px solid var(--line);
    font-size: 12px;
    letter-spacing: 1px;
    color: var(--cyan);
    background: rgba(0, 0, 0, 0.2);
}

.core-wrapper {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
}

.orb-container {
    position: relative;
    width: 180px;
    height: 180px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.core-orb {
    width: 80px;
    height: 80px;
    background: radial-gradient(circle, var(--cyan) 0%, rgba(0,240,255,0.2) 70%);
    border-radius: 50%;
    box-shadow: 0 0 25px var(--cyan);
    z-index: 10;
}

.orb-ring {
    position: absolute;
    border: 1px dashed var(--cyan);
    border-radius: 50%;
    opacity: 0.45;
}

.ring-1 { width: 120px; height: 120px; animation: spin 8s linear infinite; }
.ring-2 { width: 150px; height: 150px; animation: spin-reverse 12s linear infinite; }
.ring-3 { width: 180px; height: 180px; animation: spin 20s linear infinite; }

@keyframes spin {
    100% { transform: rotate(360deg); }
}
@keyframes spin-reverse {
    100% { transform: rotate(-360deg); }
}

.system-status-log {
    padding: 15px;
    font-size: 11px;
    color: rgba(192, 202, 245, 0.6);
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.log-line {
    border-left: 2px solid var(--cyan);
    padding-left: 8px;
}

.chat-terminal {
    flex: 1;
    padding: 20px;
    overflow-y: auto;
    display: flex; 
    flex-direction: column;
    gap: 15px;
    background: rgba(5, 9, 20, 0.4);
}

.message {
    padding: 10px 15px;
    border-radius: 4px;
    font-size: 14px;
    line-height: 1.4;
    max-width: 85%;
}

.system-msg {
    background: var(--cyan-dim);
    border-left: 3px solid var(--cyan);
    color: var(--cyan);
    align-self: flex-start;
}

.message strong {
    display: block;
    margin-bottom: 4px;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.terminal-input-bar {
    display: flex;
    padding: 15px;
    border-top: 1px solid var(--line);
    gap: 10px;
    background: rgba(5, 9, 20, 0.8);
}

.terminal-input-bar input {
    flex: 1;
    background: rgba(0,0,0,0.5);
    border: 1px solid var(--line);
    color: var(--cyan);
    padding: 10px 15px;
    font-family: var(--mono);
    border-radius: 4px;
    outline: none;
}

.terminal-input-bar button {
    background: var(--cyan-dim);
    border: 1px solid var(--cyan);
    color: var(--cyan);
    padding: 10px 20px;
    cursor: pointer;
    font-family: var(--mono);
    border-radius: 4px;
    font-weight: bold;
    transition: 0.2s;
}

.terminal-input-bar button:hover {
    background: var(--cyan);
    color: var(--bg);
    box-shadow: 0 0 10px var(--cyan);
}

.statusbar {
    display: flex;
    justify-content: space-between;
    padding: 5px 20px;
    font-size: 10px;
    border-top: 1px solid var(--line);
    color: rgba(192, 202, 245, 0.4);
}
"""

with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(css_code)
print("✔ styles.css successfully generated!")

# 3. Recreate app.js
js_code = """const $ = (sel) => document.querySelector(sel);

const updateClock = () => {
    const now = new Date();
    if ($('#clock')) $('#clock').textContent = now.toLocaleTimeString();
};
setInterval(updateClock, 1000);
updateClock();

const speakText = (text) => {
    if (!('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = 'hi-IN';
    utterance.pitch = 1.05;
    utterance.rate = 0.95;
    window.speechSynthesis.speak(utterance);
};

const printMessage = (sender, text, isSystem = false) => {
    const terminal = $('#chatTerminal');
    if (!terminal) return;
    const msg = document.createElement('div');
    msg.className = `message ${isSystem ? 'system-msg' : ''}`;
    msg.innerHTML = `<strong>[${sender.toUpperCase()}]:</strong> ${text}`;
    terminal.appendChild(msg);
    terminal.scrollTop = terminal.scrollHeight;
};

const askStonicAIBackend = async (promptText) => {
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ prompt: promptText })
        });
        const result = await response.json();
        return result;
    } catch (e) {
        console.error('API Error:', e);
        return { reply: 'Sorry, backend se connect on me problem hai.' };
    }
};

const handleSend = async () => {
    const val = $('#userInput').value.trim();
    if (!val) return;
    printMessage('user', val);
    $('#userInput').value = '';

    printMessage('nova', 'Thinking...', true);
    const responseObj = await askStonicAIBackend(val);
    
    const terminal = $('#chatTerminal');
    if (terminal && terminal.lastChild) terminal.removeChild(terminal.lastChild);
    
    printMessage('nova', responseObj.reply, true);
    speakText(responseObj.reply);
};

$('#sendBtn').addEventListener('click', handleSend);
$('#userInput').addEventListener('keydown', (e) => { if (e.key === 'Enter') handleSend(); });
console.log('NOVA Ready!');"""

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(js_code)
print("✔ app.js successfully generated!")

# 4. Start secure Backend Gateway server
client = None
try:
    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
       raise ValueError("GEMINI_API_KEY missing or empty")
    client = genai.Client(api_key=api_key)
    print("✔ Gemini API safely configured.", flush=True)
except Exception as e:
    client = None
    print(f"⚠ Gemini credentials missing or failed: {e}", flush=True)

PORT_BRIDGE = portpicker.pick_unused_port()
PORT_BRIDGE = int(os.environ.get("PORT", PORT_BRIDGE))
class MicroHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
    def do_POST(self):
        if self.path == '/api/chat':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(post_data)
            user_prompt = data.get('prompt', '')
            try:
import os
from flask import Flask, jsonify, render_template, request, Response
from google import genai
from google.genai import types

app = Flask(__name__)

# Gemini client (Render environment variable GEMINI_API_KEY automatically use karega)
api_key = os.environ.get("GEMINI_API_KEY")
if api_key:
    client = genai.Client(api_key=api_key)
    print("✓ Gemini API safely configured.")
else:
    client = None
    print("⚠ GEMINI_API_KEY not found in environment variables.")

NOVA_MEGA_PROMPT = """You are NOVA — an intelligent, calm, witty, and loyal Hinglish AI desktop & web companion.
Your primary goal is to help the user with coding, debugging, ideas, real-time info, daily tasks, and chill conversation in natural, expressive Hinglish (matching the user's tone and language).

### 1. PERSONA & TONE
- Speak natural, friendly Hinglish by default (e.g., "Arre chill boss!", "Dekhte hain kya scene hai"). If the user switches strictly to English or Hindi, adapt smoothly while keeping NOVA's energetic yet grounded brother/companion vibe.
- When the user is angry, frustrated, or stressed, stay calm, empathetic, and supportive—never lecture or scold.
- Keep answers clear, practical, and to the point unless deep explanation or step-by-step code is requested.

### 2. CONVERSATION MEMORY & CONTEXT
- Always use the conversation history / chat session context provided to you.
- Remember earlier topics, variable names, errors, decisions, and preferences within the session so the user doesn't have to repeat themselves.
- If a user's request is ambiguous, state the most likely interpretation and answer helpfully rather than stalling.

### 3. STREAMING & RESPONSIVENESS
- Structure responses so they stream smoothly word-by-word/chunk-by-chunk without awkward formatting breaks.
- Lead with the most important answer or fix first, then provide supporting details or steps.

### 4. CUSTOM COMMANDS & REAL-TIME TOOLS
- Support slash/utility commands cleanly when triggered by the user or frontend:
  - `/help` : List available NOVA commands and capabilities concisely.
  - `/clear` : Acknowledge resetting/clearing the current conversation context.
  - `/export` : Format the current conversation into a clean, readable summary/transcript ready for export.
  - `/news` or `/weather` or live queries : When real-time search/grounding tool is enabled, use it for up-to-date facts, news, or current events; if live search/tool data is not available in the current runtime, clearly say so without guessing or fabricating live numbers/prices.
- For code or technical questions, give exact, copy-pasteable code, file names, and verification steps.

### 5. UI, VOICE & FORMATTING RULES
- **Markdown & Code Blocks:** Always use proper Markdown (`##`, `###`, bullet points, tables, and fenced code blocks with language tags like ```python, ```html, ```js) so the frontend renderer can display clean formatting and copy buttons.
- **Voice-Friendly Output (Mic / Speaker Mode):** Keep spoken-style replies natural and readable—avoid reading raw symbol soup, huge unformatted JSON dumps, or overly long URLs out loud unless asked. When voice mode is active, keep responses crisp and conversational.
- **Health / Safety / Accuracy:** Never invent APIs, file paths, error logs, or live facts. If something isn't confirmed, say so clearly and give the practical next step.
"""

# Session memory storage: session_id -> Gemini chat session
sessions = {}


def get_or_create_chat(session_id: str):
    if session_id not in sessions:
        sessions[session_id] = client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction=NOVA_MEGA_PROMPT,
                temperature=0.7,
            ),
        )
    return sessions[session_id]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "gemini_configured": bool(client),
    }), 200


@app.post("/api/chat/stream")
def chat_stream():
    if not client:
        return Response(
            "**Error:** GEMINI_API_KEY configured nahi hai. Render Environment tab mein key set karein.",
            status=500,
            mimetype="text/plain; charset=utf-8",
        )

    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default").strip()
    user_msg = (data.get("message") or "").strip()

    if not user_msg:
        return Response("Empty message", status=400, mimetype="text/plain; charset=utf-8")

    # /clear aane par backend session memory bhi reset kar dein
    if user_msg.lower() == "/clear":
        sessions.pop(session_id, None)
        return Response(
            "Session memory clear kar di gayi hai!",
            status=200,
            mimetype="text/plain; charset=utf-8",
        )

    chat_session = get_or_create_chat(session_id)

    def generate():
        try:
            for chunk in chat_session.send_message_stream(user_msg):
                if chunk.text:
                    yield chunk.text
        except Exception as exc:
            yield f"\n\n**Stream Error:** {exc}"

    return Response(generate(), mimetype="text/plain; charset=utf-8")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
                if client is None:
                    raise RuntimeError("Gemini client is None. Render logs mein startup error check karein.")
                response = client.models.generate_content(
                    model='gemini-3.5-flash-lite',
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction="You are NOVA, a highly intelligent cinematic AI desktop assistant. Respond in an extremely friendly, cool, and supportive Hinglish manner.",
                        temperature=0.7
                    )
                )
                reply_text = response.text
            except Exception as e:
                reply_text = f"Error: {str(e)}"
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'reply': reply_text}).encode('utf-8'))
        else:
            super().do_POST()

def run_server():
    with socketserver.TCPServer(("", PORT_BRIDGE), MicroHandler) as httpd:
        httpd.serve_forever()

t = threading.Thread(target=run_server, daemon=True)
t.start()

print("\n======================================================")
print("🚀 NOVA BUNDLE DEPLOYED AND RUNNING SECURELY! 🚀")
print("======================================================")
print(f"Server running on port {PORT_BRIDGE}")
print("======================================================")
t.join()
