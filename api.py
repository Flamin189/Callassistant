import os
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse

from modules.stt import SpeechToText
from modules.llm import LLM
from modules.tts import TextToSpeech
from modules.session_manager import SessionManager

app = FastAPI(
    title="AI Voice Assistant API",
    version="2.0"
)

print("Loading AI Models...")

stt = SpeechToText()
llm = LLM()
tts = TextToSpeech()
session_manager = SessionManager()

print("AI Ready.\n")


# =====================================================
# START CALL
# =====================================================

@app.post("/start-call")
async def start_call():

    session_id = session_manager.create_session()

    print(f"\nNew Call Started : {session_id}")

    return {

        "success": True,

        "session_id": session_id

    }


# =====================================================
# PROCESS AUDIO
# =====================================================

@app.post("/process-audio")
async def process_audio(

        session_id: str = Form(...),

        audio: UploadFile = File(...)

):

    try:

        customer_folder = session_manager.get_customer_folder(
            session_id
        )

        ai_folder = session_manager.get_ai_folder(
            session_id
        )

        count = len(os.listdir(customer_folder)) + 1

        customer_audio = os.path.join(

            customer_folder,

            f"{count:03}.wav"

        )

        with open(customer_audio, "wb") as buffer:

            shutil.copyfileobj(

                audio.file,

                buffer

            )

        print(f"\nCustomer Audio : {customer_audio}")

        user_text = stt.transcribe(customer_audio)

        print(f"\nUser : {user_text}")

        ai_response = llm.generate(

            session_id,

            user_text

        )

        print(f"\nAssistant : {ai_response}")

        generated_audio = tts.speak(ai_response)

        ai_audio = os.path.join(

            ai_folder,

            f"{count:03}.mp3"

        )

        shutil.copy(

            generated_audio,

            ai_audio

        )

        return FileResponse(

            ai_audio,

            media_type="audio/wav",

            filename="response.wav"

        )

    except Exception as e:

        print(e)

        return JSONResponse(

            status_code=500,

            content={

                "success": False,

                "message": str(e)

            }

        )


# =====================================================
# END CALL
# =====================================================

@app.post("/end-call")
async def end_call(

        session_id: str = Form(...)

):

    print(f"\nCall Ended : {session_id}")

    return {

        "success": True,

        "message": "Session Closed"

    }
    
    
