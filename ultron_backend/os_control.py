import os
import subprocess
import shutil
import time
import asyncio
import keyboard
import win32com.client
from gtts import gTTS
import webbrowser
from pathlib import Path
import pygetwindow as gw
import time
import pytesseract
from PIL import Image
import pyautogui as pg
from mv import open_item



# --- Paths setup ---
DESKTOP = Path(os.path.join(os.environ["USERPROFILE"], "Desktop"))
C_DRIVE = Path("C:\\")
D_DRIVE = Path("D:\\")
AUDIO_PATH = Path("ultron_voice.mp3")
winapps_launch = {
    "whatsapp": "5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
    "camera":"Microsoft.WindowsCamera_8wekyb3d8bbwe!App",
    "vs code":"Microsoft.VisualStudioCode",
    "chatgpt":"OpenAI.ChatGPT-Desktop_2p2nqsd0c76g0!ChatGPT",
    "facebook":"FACEBOOK.FACEBOOK_8xx8rvfyw5nnt!App",
    "docker":"Docker.DockerForWindows.Settings",
    "pdf editor":"Chrome._crx_bijmfebnjiccdbk.UserData.Profile1",
    "github":"Chrome._crx_mjoklffbmgbkkgg.UserData.Profile1",
    "instagram":"Facebook.InstagramBeta_8xx8rvfyw5nnt!App",
    "mails":"Chrome._crx_fmgjjdbjimcfncm.UserData.Profile1",
    "music":"Saavn.SaavnMusicRadio_ax02tpqam95xr!App",
    "linkedin":"7EE7776C.LinkedInforWindows_w1wdnht996qgy!App",
    "notepad":"Microsoft.WindowsNotepad_8wekyb3d8bbwe!App",
    "youtube":"Chrome._crx_agimnaknmldooml.UserData.Profile1",
    "calender":"microsoft.windowscommunicationsapps_8wekyb3d8b",
    "hacker rank":"Chrome._crx_idfifmnbpjogell.UserData.Profile1",
    "chrome":"Chrome",
}


def open_app(command):
    cmd = command.lower()
    for app, appid in winapps_launch.items():
        if app in cmd:
            pg.hotkey('win', 'd')
            os.system(f'explorer.exe shell:AppsFolder\\{appid}')
            return f"opening {app} sir..."
    return "App not found."

# --- Text-to-speech ---
async def speak(text: str) -> str:
    """Generate and save Ultron's voice reply"""
    try:
        tts = gTTS(text=text, lang='en-US')
        tts.save(AUDIO_PATH)
        return str(AUDIO_PATH)
    except Exception as e:
        print(f"TTS error: {e}")
        return None


# --- Main OS control handler ---
async def handle_os_command(command: str) -> str:
    command = command.lower().strip()
    response = ""

    # 1️⃣ Go to desktop
    if "desktop" in command:
        pg.hotkey('win', 'd')
        time.sleep(0.5)
        response = "going to desktop sir."

    elif "minimize" in command:
        pg.hotkey('win', 'd')
        time.sleep(0.5)
        response = "minimizing sir"

    # 2️⃣ Go to drives
    elif "c drive" in command:
        pg.hotkey('win', 'd')
        subprocess.Popen(["explorer", str(C_DRIVE)])
        response = "C drive opened sir."

    elif "d drive" in command:
        pg.hotkey('win', 'd')
        subprocess.Popen(["explorer", str(D_DRIVE)])
        response = "D drive opened sir."
    
    elif "introduce" in command:
        response="I am ultron a smart AI assistent "
    
    elif "done" in command:
        response="I am working on it.."

    elif "go to folder" in command:
        folder_name = command.split("folder")[-1].strip().replace('"', '')
        found = False
        for base in [DESKTOP, C_DRIVE, D_DRIVE]:
            path = base / folder_name
            if path.exists():
                subprocess.Popen(["explorer", str(path)])
                response = f"{folder_name} opened sir."
                found = True
                break
        if not found:
            response = f"{folder_name} folder not found sir..."
        
   
    # 4️⃣ Create new folder
    elif "create" in command and "folder" in command:
        folder_name = command.split("folder")[-1].strip().replace('"', '')
        if not folder_name:
            folder_name = "new_folder"

        try:
            # 🧠 Get active File Explorer path
            shell = win32com.client.Dispatch("Shell.Application")
            active_explorer = None
            for window in shell.Windows():
                if window and window.Name == "File Explorer":
                    active_explorer = window
                    break

            if active_explorer:
                current_path = Path(active_explorer.LocationURL.replace("file:///", "")).as_posix()
                current_path = Path(current_path)
            else:
                # fallback — use Desktop
                current_path = Path(os.path.join(os.path.expanduser("~"), "Desktop"))

            # 📁 Create folder in that path
            target = current_path / folder_name
            os.makedirs(target, exist_ok=True)
            response = f"{folder_name} folder created."

        except Exception as e:
            response = f"Error creating folder: {e}"

    # 5️⃣ Delete folder
    elif "delete folder" in command:
        folder_name = command.split("folder")[-1].strip().replace('"', '')
        deleted = False
        for base in [DESKTOP, C_DRIVE, D_DRIVE]:
            path = base / folder_name
            if path.exists():
                shutil.rmtree(path)
                response = f"Deleting folder {folder_name}."
                deleted = True
                break
        if not deleted:
            response = f"{folder_name} folder deleted sir."

    # 6️⃣ Recycle bin
    elif "recycle bin" in command:
        subprocess.Popen(["explorer", "shell:RecycleBinFolder"])
        response = "Opening recycle bin."
        



    # 🧠 Come back — open all Ultron windows except VS Code
    elif "come back" in command or "return" in command:
        try:
            found = False
            for win in gw.getAllWindows():
                title = (win.title or "").lower().strip()

                # 🎯 Target windows having 'ultron' but not 'visual studio code'
                if "ultron" in title and "visual studio code" not in title:
                    if win.isMinimized:
                        win.restore()
                        time.sleep(0.3)
                    win.activate()
                    pg.hotkey('win', 'up')  # maximize
                    time.sleep(0.5)
                    keyboard.press_and_release('f11')
                    found = True
                    await asyncio.sleep(0.3)  # small delay for stability

            if found:
                response = "There i am , sir.."
            else:
                response = "i am not able to return, sir."
        except Exception as e:
            response = f"Error restoring Ultron windows: {e}"



    # 📴 Shutdown
    elif "shut down" in command or "shutdown" in command:
        response = "Shutting down sir."
        await speak(response)
        os.system("shutdown /s /t 1")
        return response
    
    elif any(app in command for app in winapps_launch):
        response = open_app(command)


    # -----------------------------------------
    # 💬 WhatsApp Chat Handler (Microsoft Store Version)
    # Trigger: "chat <name>"
    # -----------------------------------------
    elif "chat" in command :
        try:
            

            words = command.split()
            name = None

            # Extract contact name after keyword `chat`
            if "chat" in words:
                idx = words.index("chat")
                if idx + 1 < len(words):
                    name = " ".join(words[idx + 1:])

            if not name:
                response = "To whom you want to chat , sir?"
                

            def bring_front(keyword):
                for w in gw.getAllWindows():
                    title = (w.title or "").lower()
                    if keyword.lower() in title:
                        try:
                            if w.isMinimized:
                                w.restore()
                                time.sleep(0.2)
                            w.activate()
                            time.sleep(0.2)
                            w.focus()
                            return True
                        except:
                            continue
                return False

            # ------------------------------------------
            #   SUPPORTED CHAT APPS (You can add more)
            # ------------------------------------------
            CHAT_APPS = [
                ("whatsapp", r"explorer.exe shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App"),
                ("chatgpt", r"explorer.exe shell:AppsFolder\\OpenAI.ChatGPT-Desktop_2p2nqsd0c76g0!ChatGPT")
                
                  # for WhatsApp web
            ]

            active_app = None

            # Check if any chat app is already open → then activate it
            for w in gw.getAllWindows():
                title = (w.title or "").lower()
                for key, _ in CHAT_APPS:
                    if key in title:
                        active_app = key
                        bring_front(active_app)
                        time.sleep(0.5)
                        break
                if active_app:
                    break

            # If none open → open WhatsApp by default

            
            

            # ------------------------------------------
            # Bring app to front again after launching
            # ------------------------------------------
            bring_front(active_app)
            time.sleep(0.6)

            # ------------------------------------------
            #   FOCUS SEARCH BOX
            # ------------------------------------------
            # FOCUS SEARCH BOX (with JioSaavn special key)
            if active_app in ["whatsapp", "chatgpt"]:
                pg.hotkey("ctrl", "f")
            elif active_app == "Jiosaavn":
                pg.hotkey("ctrl", "l")
              # ❤️ JioSaavn search shortcut
            else:
                pg.hotkey("ctrl", "f")


            time.sleep(0.4)

            # ------------------------------------------
            #   TYPE NAME & ENTER
            # ------------------------------------------
            pg.typewrite(name, interval=0.05)
            time.sleep(0.4)
            pg.press("down")
            pg.press("enter")

            response = f"{name} chat is here sir.."
        

        except Exception as e:
            response = f"Error opening chat: {e}"

    elif "videos" in command or "tutorials" in command:
        owner = command.replace("videos", "").replace("tutorials", "").strip()
        if owner:
            response=f"{owner} videos ,sir"
            webbrowser.open(f"https://www.youtube.com/results?search_query={owner.replace(' ', '+')}+trending+playlist&sp=EgIQAw%253D%253D")
        else:
            response="Not find, sir"
            

    elif "information" in command or "search" in command or "find" in command:

        pg.hotkey('win', 'd')
        response="one second, information is here."
    
        # Removing trigger words to extract search topic
        topic = command.replace("information", "").replace("search", "").replace("find", "")
        topic = topic.replace("mujhe", "").replace("jana", "").replace("hai", "").strip()
    
        if topic == "" or len(topic) < 2:
            topic = "Machine Learning"  # Default fallback
    
        webbrowser.open(f"https://www.google.com/search?q={topic}")


    elif "close" in command:
    
        response="Active window closed sir..."

        win = gw.getActiveWindow()
        if win:
            win.close()
            response="Window closed"
        else:
            response="No active window"
            pg.hotkey("alt", "f4")


    elif "open" in command or "click" in command:
        item = command.replace("open", "").replace("click","").strip()
        if not open_item(item):
            print("Screen par nahi mila:", item)


    elif "type" in command:
        words = command.split()
        name = None

        if "type" in words:
            idx2 = words.index("type")
            if idx2 + 1 < len(words):
                name = " ".join(words[idx2 + 1:])

        pg.typewrite(name, interval=0.05)
        time.sleep(0.4)
        pg.press("enter")
        response="done sir.."

        
    else:
        response = ""


    # ✅ Always generate voice response at end
    await speak(response)
    return response
