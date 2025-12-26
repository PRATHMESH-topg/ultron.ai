from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import uvicorn


# --- IMPORT MODULES ---

from music import (
    play_random_song, pause_song, resume_song,
    stop_song, next_song, previous_song
)
from os_control import handle_os_command




app = FastAPI()

# -------------------------------
# CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------
# HEALTH CHECK
# -------------------------------
@app.get("/")
def home():
    return {"message": "Ultron backend is running..."}


# -------------------------------
# MAIN AI COMMAND ROUTE
# -------------------------------
@app.post("/voice-command")
async def voice_command(request: Request):
    try:
        data = await request.json()
        command = data.get("command", "").lower()

        if not command:
            return {"reply": "I didn’t catch that. Please repeat."}

        # ---------------------------------------------------
        # 1️⃣ MUSIC CONTROL (Highest priority)
        # ---------------------------------------------------
        if "play" in command:
            if "favorite" in command:
                return {"reply": play_random_song("favorite")}
            if "sad" in command:
                return {"reply": play_random_song("sad")}
            if "happy" in command:
                return {"reply": play_random_song("happy")}
            if "angry" in command:
                return {"reply": play_random_song("angry")}

        if "pause" in command:
            return {"reply": pause_song()}

        if "resume" in command:
            return {"reply": resume_song()}

        if "stop" in command:
            return {"reply": stop_song()}

        if "next" in command:
            return {"reply": next_song()}

        if "previous" in command:
            return {"reply": previous_song()}


            




        # ---------------------------------------------------
        # 3️⃣ OS CONTROL (windows close, shutdown cancel, etc.)
        # ---------------------------------------------------
        os_reply = await handle_os_command(command)
        return {"reply": str(os_reply)}

    except Exception as e:
        print("❌ MAIN ERROR:", e)
        return {"reply": f"Error processing command: {e}"}


# -------------------------------
# RUN
# -------------------------------
if __name__ == "__main__":
    print("🚀 Ultron backend running on http://localhost:5050")
    uvicorn.run("main:app", host="127.0.0.1", port=5050,reload=True)
