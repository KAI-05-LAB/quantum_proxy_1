import os
from datetime import datetime # <-- NEW IMPORT ADDED HERE
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

# 1. Setup & Environment
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env!")

app = Flask(__name__)

# --- NEW: Industrial Audit Log Memory ---
# This list will temporarily store the attacks while the server runs
attack_logs = [
    {"time": "System Boot", "payload": "Initializing PQC Tunnel...", "action": "SYSTEM", "ai": "Online"}
]

# We switched to 'gemini-1.5-flash' which is more reliable for the API.
llm = LLM(
    model="gemini/gemini-1.5-flash",  # <-- Added 'gemini/' right here
    api_key=api_key
)

# 2. Define Ramesh Uncle with Memory
scammer_interrogator = Agent(
    role='Vulnerable Server Admin',
    goal='Detect contradictions and deception from attackers.',
    backstory='You are Ramesh, an IT admin. You act confused but have a perfect memory.',
    llm=llm,
    memory=True,
    verbose=True
)

# --- 3. UPGRADED: Professional SOC Dashboard ---
@app.route("/")
def home():
    # Generate the rows for the live table based on real attacks
    log_rows = ""
    for log in reversed(attack_logs): # Show newest first
        color = "#f85149" if log['action'] == "BLOCK" else "#238636" if log['action'] == "ALLOW" else "#8b949e"
        log_rows += f"""
        <tr style="border-bottom: 1px solid #30363d;">
            <td style="padding: 8px;">{log['time']}</td>
            <td style="padding: 8px;"><code>{log['payload']}</code></td>
            <td style="padding: 8px; font-size: 0.8em; max-width: 300px;">{log['ai'][:60]}...</td>
            <td style="padding: 8px; color: {color}; font-weight: bold;">{log['action']}</td>
        </tr>
        """

    return f"""
    <html>
    <head>
        <meta http-equiv="refresh" content="3"> 
    </head>
    <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0d1117; color: #c9d1d9; padding: 20px;">
        <div style="max-width: 900px; margin: 0 auto;">
            <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #30363d; padding-bottom: 10px;">
                <h1 style="color: #58a6ff; margin: 0;">🛡️ Quantum Proxy: Threat Intelligence</h1>
                <span style="background-color: #238636; color: white; padding: 5px 15px; border-radius: 20px; font-size: 0.9em;">SYSTEM ACTIVE</span>
            </div>
            
            <div style="display: flex; gap: 20px; margin-top: 20px;">
                <div style="flex: 1; background: #161b22; padding: 15px; border-radius: 8px; border: 1px solid #30363d;">
                    <h3 style="margin-top: 0; color: #8b949e;">Data Plane</h3>
                    <p><b>Protocol:</b> ML-KEM (Kyber-768)</p>
                    <p><b>Status:</b> Listening for C++ Shield</p>
                </div>
                <div style="flex: 1; background: #161b22; padding: 15px; border-radius: 8px; border: 1px solid #30363d;">
                    <h3 style="margin-top: 0; color: #8b949e;">Control Plane</h3>
                    <p><b>Agent Engine:</b> CrewAI + Gemini 1.5</p>
                    <p><b>Memory State:</b> Stateful (ChromaDB)</p>
                </div>
            </div>

            <h2 style="margin-top: 30px; border-bottom: 1px solid #30363d; padding-bottom: 10px;">Live Interception Log</h2>
            <table style="width: 100%; text-align: left; border-collapse: collapse; background: #161b22; border: 1px solid #30363d; border-radius: 8px; overflow: hidden;">
                <thead>
                    <tr style="background-color: #21262d;">
                        <th style="padding: 10px;">Timestamp</th>
                        <th style="padding: 10px;">Intercepted Payload</th>
                        <th style="padding: 10px;">AI Reasoning (Snippet)</th>
                        <th style="padding: 10px;">Action</th>
                    </tr>
                </thead>
                <tbody>
                    {log_rows}
                </tbody>
            </table>
        </div>
    </body>
    """

# --- 4. The Security Endpoint ---
@app.route('/detect', methods=['POST'])
def handle_detection():
    data = request.json
    payload = data.get('payload', 'Unknown')

    interrogation_task = Task(
        description=f"Analyze payload: '{payload}'. Check for contradictions with past messages.",
        expected_output="A response that references past context if they are lying, or a confused response if they aren't.",
        agent=scammer_interrogator
    )

    crew = Crew(
        agents=[scammer_interrogator], 
        tasks=[interrogation_task], 
        memory=True, 
        verbose=True
    )
    
    # Using try-except to catch errors gracefully so the server doesn't crash
    try:
        ai_response = crew.kickoff()
        response_text = str(ai_response)
    except Exception as e:
        print(f"ERROR executing Crew: {e}")
        response_text = "System Malfunction: AI Brain disconnected."

    # --- NEW: Save the interaction to the global memory so it shows on the dashboard ---
    decision = "BLOCK" if "BLOCK" in response_text.upper() else "ALLOW"
    timestamp = datetime.now().strftime("%H:%M:%S")
    attack_logs.append({"time": timestamp, "payload": payload, "action": decision, "ai": response_text})

    return jsonify({
        "status": "intercepted", 
        "ai_reply": response_text
    }), 200

# --- This should be the very last part of your bridge.py file ---
if __name__ == "__main__":
    print("--- 🚀 Quantum Proxy Bridge Running on Port 5000 ---")
    
    # Ensure host is set to 0.0.0.0 so IDX can route traffic to it
    # Port must be an integer (5000)
    app.run(host="0.0.0.0", port=5000, debug=True)