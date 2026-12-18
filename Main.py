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
from flask import Flask, request, Response, jsonify, render_template, make_response
from google import genai
from google.genai import types

_nova_flask_app = Flask(__name__, template_folder="templates", static_folder="static")

_nova_key = os.environ.get("GEMINI_API_KEY")
_nova_existing_client = globals().get("client")
_nova_genai_client = (
    _nova_existing_client
    if _nova_existing_client is not None
    else (genai.Client(api_key=_nova_key) if _nova_key else None)
)

NOVA_MEGA_SYSTEM_PROMPT = """You are NOVA — an intelligent, calm, witty, and loyal Hinglish AI companion.
Help with coding, debugging, trading concepts, automation, ideas, and daily tasks in natural, expressive Hinglish (matching the user's tone).
Keep explanations clear, structured, and practical. Use clean Markdown and fenced code blocks when sharing code."""

_nova_chat_sessions = {}


def _nova_get_or_create_chat(session_id: str):
    if _nova_genai_client is None:
        raise RuntimeError("GEMINI_API_KEY environment variable set nahi hai ya client initialize nahi hua.")
    if session_id not in _nova_chat_sessions:
        _nova_chat_sessions[session_id] = _nova_genai_client.chats.create(
            model=os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite"),
            config=types.GenerateContentConfig(
                system_instruction=NOVA_MEGA_SYSTEM_PROMPT,
                temperature=0.7,
            ),
        )
    return _nova_chat_sessions[session_id]


def _nova_corsify(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@_nova_flask_app.after_request
def _nova_after_request(response):
    return _nova_corsify(response)


@_nova_flask_app.route("/")
def nova_index():
    try:
        return render_template("index.html")
    except Exception:
        return jsonify({
            "app": "NOVA",
            "status": "running",
            "endpoints": ["/", "/health", "/api/chat", "/api/chat/stream"],
        }), 200


@_nova_flask_app.route("/health")
def nova_health():
    return jsonify({
        "status": "ok",
        "gemini_configured": bool(_nova_genai_client),
        "active_sessions": len(_nova_chat_sessions),
    }), 200


@_nova_flask_app.route("/api/chat", methods=["POST", "OPTIONS"])
def nova_chat_json():
    if request.method == "OPTIONS":
        return _nova_corsify(make_response("", 204))

    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default").strip()
    user_msg = (data.get("message") or data.get("prompt") or "").strip()

    if not user_msg:
        return jsonify({"error": "Empty message"}), 400

    if user_msg.lower() == "/clear":
        _nova_chat_sessions.pop(session_id, None)
        return jsonify({"reply": "Session memory clear ho gayi!"}), 200

    try:
        chat = _nova_get_or_create_chat(session_id)
        res = chat.send_message(user_msg)
        return jsonify({"reply": res.text or ""}), 200
    except Exception as exc:
        print(f"NOVA /api/chat error: {exc}", flush=True)
        return jsonify({"error": str(exc)}), 500


@_nova_flask_app.route("/api/chat/stream", methods=["POST", "OPTIONS"])
def nova_chat_stream():
    if request.method == "OPTIONS":
        return _nova_corsify(make_response("", 204))

    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default").strip()
    user_msg = (data.get("message") or data.get("prompt") or "").strip()

    if not user_msg:
        return Response("Empty message", status=400, mimetype="text/plain; charset=utf-8")

    if user_msg.lower() == "/clear":
        _nova_chat_sessions.pop(session_id, None)
        return Response("Session memory clear ho gayi!", status=200, mimetype="text/plain; charset=utf-8")

    if not _nova_genai_client:
        return Response(
            "**Error:** Render Environment Variables mein `GEMINI_API_KEY` set nahi hai.",
            status=500,
            mimetype="text/plain; charset=utf-8",
        )

    def stream_generator():
        try:
            chat = _nova_get_or_create_chat(session_id)
            for chunk in chat.send_message_stream(user_msg):
                if chunk.text:
                    yield chunk.text
        except Exception as exc:
            print(f"NOVA /api/chat/stream error: {exc}", flush=True)
            yield f"\n\n**Stream Error:** {exc}"

    return Response(stream_generator(), mimetype="text/plain; charset=utf-8")


if __name__ == "__main__":
    _nova_port = int(os.environ.get("PORT", 5000))
    _nova_flask_app.run(host="0.0.0.0", port=_nova_port, debug=False)

import json
import os
import threading
import time
from datetime import datetime, timezone
from flask import Flask, Response, jsonify, render_template, request, stream_with_context

# Support both newer google-genai SDK and legacy google-generativeai SDK
_NEW_GENAI = None
_LEGACY_GENAI = None

try:
    from google import genai as _new_genai_mod
    _NEW_GENAI = _new_genai_mod
except ImportError:
    pass

try:
    import google.generativeai as _legacy_genai_mod
    _LEGACY_GENAI = _legacy_genai_mod
except ImportError:
    pass

app = Flask(__name__)

# ==============================
# Configuration & State Store
# ==============================
GEMINI_API_KEY = (
    os.environ.get("GEMINI_API_KEY")
    or os.environ.get("GOOGLE_API_KEY")
    or ""
).strip()

PRIMARY_MODEL = (
    os.environ.get("GEMINI_MODEL")
    or os.environ.get("MODEL_NAME")
    or "gemini-2.5-flash"
).strip()

_RAW_FALLBACKS = os.environ.get(
    "GEMINI_FALLBACK_MODELS",
    "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash",
)

MODEL_CANDIDATES = []
for m in [PRIMARY_MODEL] + [x.strip() for x in _RAW_FALLBACKS.split(",") if x.strip()]:
    if m and m not in MODEL_CANDIDATES:
        MODEL_CANDIDATES.append(m)

STATE_FILE = os.environ.get("SOCIAL_STATE_FILE", "social_hub_state.json").strip()

new_client = None
if _NEW_GENAI and GEMINI_API_KEY:
    try:
        new_client = _NEW_GENAI.Client(api_key=GEMINI_API_KEY)
    except Exception:
        new_client = None

if _LEGACY_GENAI and GEMINI_API_KEY:
    try:
        _LEGACY_GENAI.configure(api_key=GEMINI_API_KEY)
    except Exception:
        pass

state_lock = threading.Lock()
sessions_lock = threading.Lock()
chat_sessions = {}

DEFAULT_SOCIAL_STATE = {
    "YouTube": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Instagram": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Facebook": {"linked": False, "channel_or_handle": "", "updated_at": None},
}


def load_social_state():
    with state_lock:
        if STATE_FILE and os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                merged = {}
                for k, v in DEFAULT_SOCIAL_STATE.items():
                    merged[k] = {**v, **(data.get(k) or {})}
                return merged
            except Exception:
                pass
        return {k: dict(v) for k, v in DEFAULT_SOCIAL_STATE.items()}


def save_social_state(state):
    with state_lock:
        if not STATE_FILE:
            return
        try:
            parent = os.path.dirname(STATE_FILE)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
        except Exception:
            pass


social_state = load_social_state()


def extract_message_and_session(data):
    payload = data if isinstance(data, dict) else {}
    message = (
        payload.get("message")
        or payload.get("prompt")
        or payload.get("msg")
        or payload.get("text")
        or ""
    )
    session_id = (
        payload.get("session_id")
        or payload.get("sessionId")
        or payload.get("thread_id")
        or "default-jarvis"
    )
    return str(message).strip(), str(session_id).strip() or "default-jarvis"


def get_history(session_id):
    with sessions_lock:
        if session_id not in chat_sessions:
            chat_sessions[session_id] = []
        return chat_sessions[session_id]


def clear_history(session_id):
    with sessions_lock:
        chat_sessions[session_id] = []


def build_system_prompt():
    with state_lock:
        linked_list = [k for k, v in social_state.items() if v.get("linked")]
    linked_str = ", ".join(linked_list) if linked_list else "None linked yet"
    return (
        "You are JARVIS / NOVA, a helpful, sharp AI assistant running inside a HUD interface. "
        "Reply in natural Hinglish, Hindi, or English matching the user's language and tone. "
        "Keep answers clear, structured, and easy to follow when read aloud via Text-to-Speech. "
        f"Currently linked social platforms in the hub: {linked_str}. "
        "When asked about YouTube, Instagram, or Facebook tasks, give actionable hooks, scripts, "
        "captions, hashtags, or workflows without pretending direct unauthenticated account control occurred."
    )


def build_prompt_with_history(prompt_text, session_id):
    history = get_history(session_id)
    history.append({"role": "user", "text": prompt_text})
    recent = history[-12:]
    transcript = "\n".join(
        f"{'User' if item['role'] == 'user' else 'Assistant'}: {item['text']}"
        for item in recent
    )
    return f"{build_system_prompt()}\n\nConversation:\n{transcript}\nAssistant:"


def has_any_ai_backend():
    return bool(GEMINI_API_KEY and (new_client is not None or _LEGACY_GENAI is not None))


def is_transient_overload_error(err):
    msg = str(err or "").lower()
    transient_markers = (
        "503",
        "unavailable",
        "high demand",
        "overloaded",
        "429",
        "resource_exhausted",
        "temporarily unavailable",
        "try again later",
    )
    return any(marker in msg for marker in transient_markers)


def generate_reply_text(prompt_text, session_id="default-jarvis"):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        return "Session memory cleared."

    if not has_any_ai_backend():
        return (
            "GEMINI_API_KEY set nahi hai. Render Environment Variables mein `GEMINI_API_KEY` add karein."
        )

    full_prompt = build_prompt_with_history(prompt_text, session_id)
    last_err = None

    for idx, model_name in enumerate(MODEL_CANDIDATES):
        try:
            if new_client is not None:
                resp = new_client.models.generate_content(
                    model=model_name,
                    contents=full_prompt,
                )
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."
            else:
                model = _LEGACY_GENAI.GenerativeModel(model_name)
                resp = model.generate_content(full_prompt)
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."

            get_history(session_id).append({"role": "assistant", "text": reply})
            return reply
        except Exception as exc:
            last_err = exc
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                time.sleep(0.4)
                continue
            raise

    raise last_err if last_err else RuntimeError("Model request failed.")


def stream_reply_chunks(prompt_text, session_id="default-jarvis"):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        yield "Memory cleared."
        return

    if not has_any_ai_backend():
        yield "GEMINI_API_KEY set nahi hai. Render Environment Variables mein GEMINI_API_KEY add karein."
        return

    full_prompt = build_prompt_with_history(prompt_text, session_id)
    collected = []
    last_err = None

    for idx, model_name in enumerate(MODEL_CANDIDATES):
        emitted_in_attempt = 0
        try:
            if new_client is not None:
                for chunk in new_client.models.generate_content_stream(
                    model=model_name,
                    contents=full_prompt,
                ):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece)
                        emitted_in_attempt += 1
                        yield piece
            else:
                model = _LEGACY_GENAI.GenerativeModel(model_name)
                for chunk in model.generate_content(full_prompt, stream=True):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece)
                        emitted_in_attempt += 1
                        yield piece

            final_reply = "".join(collected).strip()
            if final_reply:
                get_history(session_id).append({"role": "assistant", "text": final_reply})
            return
        except Exception as exc:
            last_err = exc
            # Retry on next fallback model if transient error happened before/during stream
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                if emitted_in_attempt > 0:
                    collected.append("\n")
                    yield "\n"
                time.sleep(0.35)
                continue
            break

    final_reply = "".join(collected).strip()
    if final_reply:
        get_history(session_id).append({"role": "assistant", "text": final_reply})
    if last_err and not final_reply:
        yield f"\n[Stream Error]: {last_err}"
    elif last_err and is_transient_overload_error(last_err):
        yield "\n\n*(Server load ke karan reply thoda ruk kar aaya — zaroorat ho to dobara try karein.)*"


# ==============================
# Routes (Legacy + New)
# ==============================
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    with state_lock:
        social_copy = {k: dict(v) for k, v in social_state.items()}
    return jsonify({
        "status": "ok",
        "primary_model": PRIMARY_MODEL,
        "model_candidates": MODEL_CANDIDATES,
        "ai_configured": has_any_ai_backend(),
        "sdk_mode": "google-genai" if new_client else ("google-generativeai" if _LEGACY_GENAI else "none"),
        "social_platforms": social_copy,
    })


@app.route("/api/clear", methods=["POST"])
def api_clear():
    data = request.get_json(silent=True) or {}
    _, session_id = extract_message_and_session(data)
    clear_history(session_id)
    return jsonify({"ok": True, "session_id": session_id, "message": "Cleared"})


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    message, session_id = extract_message_and_session(data)
    if not message:
        return jsonify({"error": "Message khali hai."}), 400

    try:
        reply = generate_reply_text(message, session_id=session_id)
        return jsonify({"reply": reply, "response": reply, "session_id": session_id})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/chat/stream", methods=["POST"])
def api_chat_stream():
    data = request.get_json(silent=True) or {}
    message, session_id = extract_message_and_session(data)
    if not message:
        return Response("Message khali hai.", status=400, mimetype="text/plain; charset=utf-8")

    return Response(
        stream_with_context(stream_reply_chunks(message, session_id=session_id)),
        mimetype="text/plain; charset=utf-8",
    )


@app.route("/api/social/status", methods=["GET"])
def social_status():
    with state_lock:
        return jsonify({"platforms": {k: dict(v) for k, v in social_state.items()}})


@app.route("/api/social/connect", methods=["POST"])
def social_connect():
    data = request.get_json(silent=True) or {}
    raw_platform = str(data.get("platform") or "").strip()
    platform_map = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}
    platform = platform_map.get(raw_platform.lower())

    if not platform:
        return jsonify({"error": "Unsupported platform. Use YouTube, Instagram, or Facebook."}), 400

    handle = str(data.get("handle") or "").strip()
    linked = bool(data.get("linked", True))

    with state_lock:
        social_state[platform]["linked"] = linked
        if handle:
            social_state[platform]["channel_or_handle"] = handle
        elif not linked:
            social_state[platform]["channel_or_handle"] = ""
        social_state[platform]["updated_at"] = datetime.now(timezone.utc).isoformat()
        snapshot = dict(social_state[platform])
        full_snapshot = {k: dict(v) for k, v in social_state.items()}

    save_social_state(full_snapshot)
    return jsonify({"ok": True, "platform": platform, "state": snapshot})


@app.route("/api/social/command", methods=["POST"])
def social_command():
    data = request.get_json(silent=True) or {}
    raw_platform = str(data.get("platform") or "").strip()
    platform_map = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}
    platform = platform_map.get(raw_platform.lower())

    if not platform:
        return jsonify({"error": "Unsupported platform."}), 400

    instruction = str(data.get("instruction") or "").strip()
    _, session_id = extract_message_and_session(data)
    if session_id == "default-jarvis":
        session_id = "social-hud"

    task = instruction or (
        f"Give 3 high-retention {platform} hook/content ideas, 1 clean caption, and relevant hashtags."
    )
    prompt = f"[Social Hub -> {platform}] {task}"

    try:
        reply = generate_reply_text(prompt, session_id=session_id)
        return jsonify({"ok": True, "platform": platform, "reply": reply})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500
import json
import os
import threading
import time
from datetime import datetime, timezone
from flask import Flask, Response, jsonify, render_template, request, stream_with_context

_NEW_GENAI = None
_LEGACY_GENAI = None

try:
    from google import genai as _new_genai_mod
    _NEW_GENAI = _new_genai_mod
except ImportError:
    pass

try:
    import google.generativeai as _legacy_genai_mod
    _LEGACY_GENAI = _legacy_genai_mod
except ImportError:
    pass

app = Flask(__name__)

GEMINI_API_KEY = (
    os.environ.get("GEMINI_API_KEY")
    or os.environ.get("GOOGLE_API_KEY")
    or ""
).strip()

PRIMARY_MODEL = (
    os.environ.get("GEMINI_MODEL")
    or os.environ.get("MODEL_NAME")
    or "gemini-2.5-flash"
).strip()

_RAW_FALLBACKS = os.environ.get(
    "GEMINI_FALLBACK_MODELS",
    "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash",
)

MODEL_CANDIDATES = []
for m in [PRIMARY_MODEL] + [x.strip() for x in _RAW_FALLBACKS.split(",") if x.strip()]:
    if m and m not in MODEL_CANDIDATES:
        MODEL_CANDIDATES.append(m)

STATE_FILE = os.environ.get("SOCIAL_STATE_FILE", "social_hub_state.json").strip()

new_client = None
if _NEW_GENAI and GEMINI_API_KEY:
    try:
        new_client = _NEW_GENAI.Client(api_key=GEMINI_API_KEY)
    except Exception:
        new_client = None

if _LEGACY_GENAI and GEMINI_API_KEY:
    try:
        _LEGACY_GENAI.configure(api_key=GEMINI_API_KEY)
    except Exception:
        pass

state_lock = threading.Lock()
sessions_lock = threading.Lock()
chat_sessions = {}
session_memories = {}

DEFAULT_SOCIAL_STATE = {
    "YouTube": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Instagram": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Facebook": {"linked": False, "channel_or_handle": "", "updated_at": None},
}


def load_social_state():
    with state_lock:
        if STATE_FILE and os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                return {k: {**v, **(data.get(k) or {})} for k, v in DEFAULT_SOCIAL_STATE.items()}
            except Exception:
                pass
        return {k: dict(v) for k, v in DEFAULT_SOCIAL_STATE.items()}


def save_social_state(state):
    with state_lock:
        if not STATE_FILE:
            return
        try:
            parent = os.path.dirname(STATE_FILE)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
        except Exception:
            pass


social_state = load_social_state()


def extract_message_and_session(data):
    payload = data if isinstance(data, dict) else {}
    message = (
        payload.get("message")
        or payload.get("prompt")
        or payload.get("msg")
        or payload.get("text")
        or ""
    )
    session_id = (
        payload.get("session_id")
        or payload.get("sessionId")
        or payload.get("thread_id")
        or "default-nova"
    )
    return str(message).strip(), str(session_id).strip() or "default-nova"


def get_history(session_id):
    with sessions_lock:
        if session_id not in chat_sessions:
            chat_sessions[session_id] = []
        return chat_sessions[session_id]


def clear_history(session_id):
    with sessions_lock:
        chat_sessions[session_id] = []


def get_memories(session_id):
    with sessions_lock:
        return list(session_memories.get(session_id, []))


def set_memories(session_id, mem_list):
    clean_items = [str(x).strip() for x in (mem_list or []) if str(x).strip()][:30]
    with sessions_lock:
        session_memories[session_id] = clean_items
    return clean_items


def build_system_prompt(session_id="default-nova", extra_memories=None):
    with state_lock:
        linked_list = [k for k, v in social_state.items() if v.get("linked")]
    linked_str = ", ".join(linked_list) if linked_list else "None linked yet"

    combined_mem = []
    for item in get_memories(session_id) + (extra_memories or []):
        s = str(item).strip()
        if s and s not in combined_mem:
            combined_mem.append(s)

    mem_str = "; ".join(combined_mem[:15]) if combined_mem else "None saved"
    return (
        "You are NOVA, a fast, natural human-like live voice & chat AI assistant. "
        "Keep spoken-friendly, clear, and concise responses in Hindi, Hinglish, or English matching the user. "
        f"Saved memories: {mem_str}. "
        f"Linked social platforms: {linked_str}."
    )


def build_prompt_with_history(prompt_text, session_id, extra_memories=None):
    history = get_history(session_id)
    history.append({"role": "user", "text": prompt_text})
    recent = history[-10:]
    transcript = "\n".join(
        f"{'User' if item['role'] == 'user' else 'NOVA'}: {item['text']}"
        for item in recent
    )
    return f"{build_system_prompt(session_id, extra_memories=extra_memories)}\n\nChat History:\n{transcript}\nNOVA:"


def has_any_ai_backend():
    return bool(GEMINI_API_KEY and (new_client is not None or _LEGACY_GENAI is not None))


def is_transient_overload_error(err):
    msg = str(err or "").lower()
    return any(
        k in msg
        for k in ("503", "unavailable", "high demand", "overloaded", "429", "resource_exhausted", "try again later")
    )


def generate_reply_text(prompt_text, session_id="default-nova", extra_memories=None):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        return "Session history cleared."

    if not has_any_ai_backend():
        return "GEMINI_API_KEY set nahi hai. Render Environment Variables mein `GEMINI_API_KEY` set karein."

    full_prompt = build_prompt_with_history(prompt_text, session_id, extra_memories=extra_memories)
    last_err = None

    for idx, model_name in enumerate(MODEL_CANDIDATES):
        try:
            if new_client is not None:
                resp = new_client.models.generate_content(model=model_name, contents=full_prompt)
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."
            else:
                model = _LEGACY_GENAI.GenerativeModel(model_name)
                resp = model.generate_content(full_prompt)
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."

            get_history(session_id).append({"role": "assistant", "text": reply})
            return reply
        except Exception as exc:
            last_err = exc
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                time.sleep(0.2)
                continue
            raise

    raise last_err if last_err else RuntimeError("Model request failed.")


def stream_reply_chunks(prompt_text, session_id="default-nova", extra_memories=None):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        yield "History cleared."
        return

    if not has_any_ai_backend():
        yield "GEMINI_API_KEY set nahi hai. Render Environment Variables mein GEMINI_API_KEY set karein."
        return

    full_prompt = build_prompt_with_history(prompt_text, session_id, extra_memories=extra_memories)
    collected = []
    last_err = None

    for idx, model_name in enumerate(MODEL_CANDIDATES):
        emitted_in_attempt = 0
        try:
            if new_client is not None:
                for chunk in new_client.models.generate_content_stream(model=model_name, contents=full_prompt):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece)
                        emitted_in_attempt += 1
                        yield piece
            else:
                model = _LEGACY_GENAI.GenerativeModel(model_name)
                for chunk in model.generate_content(full_prompt, stream=True):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece)
                        emitted_in_attempt += 1
                        yield piece

            final_reply = "".join(collected).strip()
            if final_reply:
                get_history(session_id).append({"role": "assistant", "text": final_reply})
            return
        except Exception as exc:
            last_err = exc
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                if emitted_in_attempt > 0:
                    collected.append("\n")
                    yield "\n"
                time.sleep(0.2)
                continue
            break

    final_reply = "".join(collected).strip()
    if final_reply:
        get_history(session_id).append({"role": "assistant", "text": final_reply})
    if last_err and not final_reply:
        yield f"\n[Stream Error]: {last_err}"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/manifest.json")
def manifest():
    svg_icon = (
        "data:image/svg+xml,"
        "%3Csvg xmlns='[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)' viewBox='0 0 64 64'%3E"
        "%3Crect width='64' height='64' rx='14' fill='%23030a12'/%3E"
        "%3Ccircle cx='32' cy='32' r='20' fill='none' stroke='%2338bdf8' stroke-width='3'/%3E"
        "%3Ccircle cx='32' cy='32' r='8' fill='%23a855f7'/%3E"
        "%3C/svg%3E"
    )
    payload = {
        "name": "NOVA Assistant",
        "short_name": "NOVA",
        "id": "/?mode=app",
        "start_url": "/?mode=app",
        "scope": "/",
        "display": "standalone",
        "background_color": "#030a12",
        "theme_color": "#030a12",
        "icons": [
            {
                "src": svg_icon,
                "sizes": "any",
                "type": "image/svg+xml",
                "purpose": "any"
            }
        ]
    }
    return Response(json.dumps(payload), mimetype="application/manifest+json; charset=utf-8")


@app.route("/sw.js")
def service_worker():
    sw_code = (
        "self.addEventListener('install', (e) => { self.skipWaiting(); });\n"
        "self.addEventListener('activate', (e) => { e.waitUntil(self.clients.claim()); });\n"
        "self.addEventListener('fetch', (event) => {\n"
        "  if (event.request.method !== 'GET') return;\n"
        "  event.respondWith(fetch(event.request).catch(() => caches.match(event.request)));\n"
        "});\n"
    )
    return Response(sw_code, mimetype="application/javascript; charset=utf-8")


@app.route("/health")
def health():
    with state_lock:
        social_copy = {k: dict(v) for k, v in social_state.items()}
    return jsonify({
        "status": "ok",
        "primary_model": PRIMARY_MODEL,
        "model_candidates": MODEL_CANDIDATES,
        "ai_configured": has_any_ai_backend(),
        "social_platforms": social_copy,
    })


@app.route("/api/history/<session_id>", methods=["GET"])
def get_session_history(session_id):
    return jsonify({"session_id": session_id, "history": get_history(session_id)})


@app.route("/api/memory", methods=["GET", "POST"])
def memory_endpoint():
    if request.method == "GET":
        sid = (request.args.get("session_id") or "default-nova").strip()
        return jsonify({"session_id": sid, "memories": get_memories(sid)})

    data = request.get_json(silent=True) or {}
    _, sid = extract_message_and_session(data)
    incoming = data.get("memories")
    if isinstance(incoming, list):
        saved = set_memories(sid, incoming)
    else:
        note = str(data.get("note") or data.get("memory") or "").strip()
        cur = get_memories(sid)
        if note and note not in cur:
            cur.insert(0, note)
        saved = set_memories(sid, cur)
    return jsonify({"ok": True, "session_id": sid, "memories": saved})


@app.route("/api/clear", methods=["POST"])
def api_clear():
    data = request.get_json(silent=True) or {}
    _, session_id = extract_message_and_session(data)
    clear_history(session_id)
    return jsonify({"ok": True, "session_id": session_id, "message": "Cleared"})


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    message, session_id = extract_message_and_session(data)
    extra_mem = data.get("memories") if isinstance(data.get("memories"), list) else None
    if not message:
        return jsonify({"error": "Message khali hai."}), 400
    try:
        reply = generate_reply_text(message, session_id=session_id, extra_memories=extra_mem)
        return jsonify({"reply": reply, "response": reply, "session_id": session_id})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/chat/stream", methods=["POST"])
def api_chat_stream():
    data = request.get_json(silent=True) or {}
    message, session_id = extract_message_and_session(data)
    extra_mem = data.get("memories") if isinstance(data.get("memories"), list) else None
    if not message:
        return Response("Message khali hai.", status=400, mimetype="text/plain; charset=utf-8")

    return Response(
        stream_with_context(stream_reply_chunks(message, session_id=session_id, extra_memories=extra_mem)),
        mimetype="text/plain; charset=utf-8",
    )


@app.route("/api/social/status", methods=["GET"])
def social_status():
    with state_lock:
        return jsonify({"platforms": {k: dict(v) for k, v in social_state.items()}})


@app.route("/api/social/connect", methods=["POST"])
def social_connect():
    data = request.get_json(silent=True) or {}
    raw_platform = str(data.get("platform") or "").strip()
    platform_map = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}
    platform = platform_map.get(raw_platform.lower())
    if not platform:
        return jsonify({"error": "Unsupported platform."}), 400

    handle = str(data.get("handle") or "").strip()
    linked = bool(data.get("linked", True))
    with state_lock:
        social_state[platform]["linked"] = linked
        social_state[platform]["channel_or_handle"] = handle if (handle and linked) else ""
        social_state[platform]["updated_at"] = datetime.now(timezone.utc).isoformat()
        snapshot = dict(social_state[platform])
        full_snapshot = {k: dict(v) for k, v in social_state.items()}
    save_social_state(full_snapshot)
    return jsonify({"ok": True, "platform": platform, "state": snapshot})


@app.route("/api/social/command", methods=["POST"])
def social_command():
    data = request.get_json(silent=True) or {}
    raw_platform = str(data.get("platform") or "").strip()
    platform_map = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}
    platform = platform_map.get(raw_platform.lower())
    if not platform:
        return jsonify({"error": "Unsupported platform."}), 400

    instruction = str(data.get("instruction") or "").strip()
    _, session_id = extract_message_and_session(data)
    prompt = f"[Social Hub -> {platform}] {instruction or f'Give 3 fast {platform} content ideas and 1 caption.'}"
    try:
        reply = generate_reply_text(prompt, session_id=session_id)
        return jsonify({"ok": True, "platform": platform, "reply": reply})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
import json
import os
import threading
import time
from datetime import datetime, timezone
from flask import Flask, Response, jsonify, render_template, request, stream_with_context
from werkzeug.utils import secure_filename

_NEW_GENAI = None
_LEGACY_GENAI = None

try:
    from google import genai as _new_genai_mod
    _NEW_GENAI = _new_genai_mod
except ImportError:
    pass

try:
    import google.generativeai as _legacy_genai_mod
    _LEGACY_GENAI = _legacy_genai_mod
except ImportError:
    pass

app = Flask(__name__)

GEMINI_API_KEY = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
PRIMARY_MODEL = (os.environ.get("GEMINI_MODEL") or os.environ.get("MODEL_NAME") or "gemini-2.5-flash").strip()
_RAW_FALLBACKS = os.environ.get("GEMINI_FALLBACK_MODELS", "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash")

MODEL_CANDIDATES = []
for m in [PRIMARY_MODEL] + [x.strip() for x in _RAW_FALLBACKS.split(",") if x.strip()]:
    if m and m not in MODEL_CANDIDATES:
        MODEL_CANDIDATES.append(m)

STATE_FILE = os.environ.get("SOCIAL_STATE_FILE", "social_hub_state.json").strip()
UPLOAD_DIR = os.environ.get("NOVA_UPLOAD_DIR", "/tmp/nova_uploads").strip()

new_client = None
if _NEW_GENAI and GEMINI_API_KEY:
    try:
        new_client = _NEW_GENAI.Client(api_key=GEMINI_API_KEY)
    except Exception:
        new_client = None

if _LEGACY_GENAI and GEMINI_API_KEY:
    try:
        _LEGACY_GENAI.configure(api_key=GEMINI_API_KEY)
    except Exception:
        pass

state_lock = threading.Lock()
sessions_lock = threading.Lock()
chat_sessions = {}
session_memories = {}
uploaded_library = []

DEFAULT_SOCIAL_STATE = {
    "YouTube": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Instagram": {"linked": False, "channel_or_handle": "", "updated_at": None},
    "Facebook": {"linked": False, "channel_or_handle": "", "updated_at": None},
}


def load_social_state():
    with state_lock:
        if STATE_FILE and os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                return {k: {**v, **(data.get(k) or {})} for k, v in DEFAULT_SOCIAL_STATE.items()}
            except Exception:
                pass
        return {k: dict(v) for k, v in DEFAULT_SOCIAL_STATE.items()}


def save_social_state(state):
    with state_lock:
        if not STATE_FILE:
            return
        try:
            parent = os.path.dirname(STATE_FILE)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
        except Exception:
            pass


social_state = load_social_state()


def extract_message_and_session(data):
    payload = data if isinstance(data, dict) else {}
    message = payload.get("message") or payload.get("prompt") or payload.get("msg") or payload.get("text") or ""
    session_id = payload.get("session_id") or payload.get("sessionId") or payload.get("thread_id") or "default-nova"
    return str(message).strip(), str(session_id).strip() or "default-nova"


def get_history(session_id):
    with sessions_lock:
        return chat_sessions.setdefault(session_id, [])


def clear_history(session_id):
    with sessions_lock:
        chat_sessions[session_id] = []


def get_memories(session_id):
    with sessions_lock:
        return list(session_memories.get(session_id, []))


def set_memories(session_id, mem_list):
    clean = [str(x).strip() for x in (mem_list or []) if str(x).strip()][:30]
    with sessions_lock:
        session_memories[session_id] = clean
    return clean


def has_any_ai_backend():
    return bool(GEMINI_API_KEY and (new_client is not None or _LEGACY_GENAI is not None))


def is_transient_overload_error(err):
    msg = str(err or "").lower()
    return any(k in msg for k in ("503", "unavailable", "high demand", "overloaded", "429", "resource_exhausted", "try again later"))


def build_prompt(prompt_text, session_id, extra_memories=None):
    with state_lock:
        linked = [k for k, v in social_state.items() if v.get("linked")]
    mem = []
    for item in get_memories(session_id) + (extra_memories or []):
        s = str(item).strip()
        if s and s not in mem:
            mem.append(s)
    history = get_history(session_id)
    history.append({"role": "user", "text": prompt_text})
    transcript = "\n".join(f"{'User' if x['role']=='user' else 'NOVA'}: {x['text']}" for x in history[-10:])
    return (
        f"You are NOVA, a fast bilingual AI assistant. Memories: {'; '.join(mem[:15]) or 'None'}. "
        f"Linked Social: {', '.join(linked) or 'None'}.\n\nHistory:\n{transcript}\nNOVA:"
    )


def generate_reply_text(prompt_text, session_id="default-nova", extra_memories=None):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        return "History cleared."
    if not has_any_ai_backend():
        return "GEMINI_API_KEY set nahi hai."
    full_prompt = build_prompt(prompt_text, session_id, extra_memories)
    last_err = None
    for idx, model_name in enumerate(MODEL_CANDIDATES):
        try:
            if new_client is not None:
                resp = new_client.models.generate_content(model=model_name, contents=full_prompt)
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."
            else:
                resp = _LEGACY_GENAI.GenerativeModel(model_name).generate_content(full_prompt)
                reply = (getattr(resp, "text", None) or "").strip() or "Koi jawab nahi mila."
            get_history(session_id).append({"role": "assistant", "text": reply})
            return reply
        except Exception as exc:
            last_err = exc
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                time.sleep(0.2)
                continue
            raise
    raise last_err


def stream_reply_chunks(prompt_text, session_id="default-nova", extra_memories=None):
    if prompt_text.strip().lower() in ("/clear", "clear"):
        clear_history(session_id)
        yield "History cleared."
        return
    if not has_any_ai_backend():
        yield "GEMINI_API_KEY set nahi hai."
        return
    full_prompt = build_prompt(prompt_text, session_id, extra_memories)
    collected = []
    last_err = None
    for idx, model_name in enumerate(MODEL_CANDIDATES):
        emitted = 0
        try:
            if new_client is not None:
                for chunk in new_client.models.generate_content_stream(model=model_name, contents=full_prompt):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece); emitted += 1; yield piece
            else:
                for chunk in _LEGACY_GENAI.GenerativeModel(model_name).generate_content(full_prompt, stream=True):
                    piece = getattr(chunk, "text", None) or ""
                    if piece:
                        collected.append(piece); emitted += 1; yield piece
            final = "".join(collected).strip()
            if final:
                get_history(session_id).append({"role": "assistant", "text": final})
            return
        except Exception as exc:
            last_err = exc
            if is_transient_overload_error(exc) and idx < len(MODEL_CANDIDATES) - 1:
                if emitted > 0:
                    collected.append("\n"); yield "\n"
                time.sleep(0.2)
                continue
            break
    final = "".join(collected).strip()
    if final:
        get_history(session_id).append({"role": "assistant", "text": final})
    if last_err and not final:
        yield f"\n[Stream Error]: {last_err}"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/manifest.json")
def manifest():
    svg_icon = (
        "data:image/svg+xml,"
        "%3Csvg xmlns='[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)' viewBox='0 0 64 64'%3E"
        "%3Crect width='64' height='64' rx='14' fill='%23030a12'/%3E"
        "%3Ccircle cx='32' cy='32' r='20' fill='none' stroke='%2338bdf8' stroke-width='3'/%3E"
        "%3Ccircle cx='32' cy='32' r='8' fill='%23a855f7'/%3E"
        "%3C/svg%3E"
    )
    payload = {
        "name": "NOVA Assistant",
        "short_name": "NOVA",
        "id": "/?mode=app",
        "start_url": "/?mode=app",
        "scope": "/",
        "display": "standalone",
        "background_color": "#030a12",
        "theme_color": "#030a12",
        "icons": [{"src": svg_icon, "sizes": "any", "type": "image/svg+xml", "purpose": "any"}],
    }
    return Response(json.dumps(payload), mimetype="application/manifest+json; charset=utf-8")


@app.route("/sw.js")
def service_worker():
    sw = (
        "self.addEventListener('install', () => self.skipWaiting());\n"
        "self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));\n"
        "self.addEventListener('fetch', (e) => { if (e.request.method==='GET') e.respondWith(fetch(e.request).catch(()=>caches.match(e.request))); });\n"
    )
    return Response(sw, mimetype="application/javascript; charset=utf-8")


@app.route("/health")
def health():
    with state_lock:
        social_copy = {k: dict(v) for k, v in social_state.items()}
    return jsonify({"status": "ok", "primary_model": PRIMARY_MODEL, "model_candidates": MODEL_CANDIDATES, "ai_configured": has_any_ai_backend(), "social_platforms": social_copy})


@app.route("/api/upload", methods=["POST"])
def api_upload():
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"error": "File missing."}), 400
    safe_name = secure_filename(file.filename) or "upload.bin"
    saved_path = None
    size = 0
    try:
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        saved_path = os.path.join(UPLOAD_DIR, safe_name)
        file.save(saved_path)
        size = os.path.getsize(saved_path)
    except Exception:
        content = file.read()
        size = len(content)
    entry = {"name": safe_name, "size": size, "type": file.mimetype or "file", "uploaded_at": datetime.now(timezone.utc).isoformat()}
    with sessions_lock:
        uploaded_library.insert(0, entry)
        del uploaded_library[50:]
    return jsonify({"ok": True, "file": entry, "saved_path": saved_path})


@app.route("/api/history/<session_id>", methods=["GET"])
def api_history(session_id):
    return jsonify({"session_id": session_id, "history": get_history(session_id)})


@app.route("/api/memory", methods=["GET", "POST"])
def api_memory():
    if request.method == "GET":
        sid = (request.args.get("session_id") or "default-nova").strip()
        return jsonify({"session_id": sid, "memories": get_memories(sid)})
    data = request.get_json(silent=True) or {}
    _, sid = extract_message_and_session(data)
    incoming = data.get("memories")
    if isinstance(incoming, list):
        saved = set_memories(sid, incoming)
    else:
        note = str(data.get("note") or data.get("memory") or "").strip()
        cur = get_memories(sid)
        if note and note not in cur:
            cur.insert(0, note)
        saved = set_memories(sid, cur)
    return jsonify({"ok": True, "session_id": sid, "memories": saved})


@app.route("/api/clear", methods=["POST"])
def api_clear():
    data = request.get_json(silent=True) or {}
    _, sid = extract_message_and_session(data)
    clear_history(sid)
    return jsonify({"ok": True, "session_id": sid, "message": "Cleared"})


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    msg, sid = extract_message_and_session(data)
    extra_mem = data.get("memories") if isinstance(data.get("memories"), list) else None
    if not msg:
        return jsonify({"error": "Message khali hai."}), 400
    try:
        reply = generate_reply_text(msg, session_id=sid, extra_memories=extra_mem)
        return jsonify({"reply": reply, "response": reply, "session_id": sid})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/chat/stream", methods=["POST"])
def api_chat_stream():
    data = request.get_json(silent=True) or {}
    msg, sid = extract_message_and_session(data)
    extra_mem = data.get("memories") if isinstance(data.get("memories"), list) else None
    if not msg:
        return Response("Message khali hai.", status=400, mimetype="text/plain; charset=utf-8")
    return Response(stream_with_context(stream_reply_chunks(msg, session_id=sid, extra_memories=extra_mem)), mimetype="text/plain; charset=utf-8")


@app.route("/api/social/status", methods=["GET"])
def social_status():
    with state_lock:
        return jsonify({"platforms": {k: dict(v) for k, v in social_state.items()}})


@app.route("/api/social/connect", methods=["POST"])
def social_connect():
    data = request.get_json(silent=True) or {}
    raw = str(data.get("platform") or "").strip().lower()
    platform = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}.get(raw)
    if not platform:
        return jsonify({"error": "Unsupported platform."}), 400
    linked = bool(data.get("linked", True))
    handle = str(data.get("handle") or "").strip()
    with state_lock:
        social_state[platform]["linked"] = linked
        social_state[platform]["channel_or_handle"] = handle if (handle and linked) else ""
        social_state[platform]["updated_at"] = datetime.now(timezone.utc).isoformat()
        snap = dict(social_state[platform])
        full = {k: dict(v) for k, v in social_state.items()}
    save_social_state(full)
    return jsonify({"ok": True, "platform": platform, "state": snap})


@app.route("/api/social/command", methods=["POST"])
def social_command():
    data = request.get_json(silent=True) or {}
    raw = str(data.get("platform") or "").strip().lower()
    platform = {k.lower(): k for k in DEFAULT_SOCIAL_STATE}.get(raw)
    if not platform:
        return jsonify({"error": "Unsupported platform."}), 400
    inst = str(data.get("instruction") or "").strip()
    _, sid = extract_message_and_session(data)
    try:
        reply = generate_reply_text(f"[Social Hub -> {platform}] {inst or f'Give 3 fast {platform} hooks and 1 caption.'}", session_id=sid)
        return jsonify({"ok": True, "platform": platform, "reply": reply})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
