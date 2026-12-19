import io
import os
import re
import edge_tts
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title="SuaraKita TTS")

class TTSRequest(BaseModel):
    text: str = Field(min_length=1)
    gender: str = "female"
    voice_type: str = "dewasa"
    vibe: str = "ceria"

VOICES = {
    "male": "id-ID-ArdiNeural",
    "female": "id-ID-GadisNeural",
}

TYPE_SETTINGS = {
    "muda": (6, 1),
    "dewasa": (0, 0),
    "tenang": (-8, -1),
    "tegas": (-3, -2),
    "lembut": (-6, 1),
    "elegan": (-2, 2),
}
VIBE_SETTINGS = {
    "ceria": (7, 2),
    "sedih": (-9, -2),
    "puitis": (-5, 1),
    "dramatis": (-2, 3),
    "tenang": (-8, -1),
    "semangat": (10, 2),
    "narator cerita": (-2, 0),
}

@app.get("/health")
async def health():
    return {"ok": True, "app": "SuaraKita"}

@app.post("/api/tts")
async def create_audio(req: TTSRequest):
    text = req.text.strip()
    if not text:
        raise HTTPException(400, "Tulis narasi terlebih dahulu.")
    # TTS providers impose request-size/time limits. Split long scripts into
    # manageable paragraphs and concatenate the returned MP3 streams.
    if len(text) > 12000:
        raise HTTPException(413, "Narasi terlalu panjang untuk satu proses. Bagi menjadi beberapa bagian (maksimal 12.000 karakter per proses).")

    voice = VOICES.get(req.gender, VOICES["female"])
    tr, tp = TYPE_SETTINGS.get(req.voice_type, TYPE_SETTINGS["dewasa"])
    vr, vp = VIBE_SETTINGS.get(req.vibe.lower(), VIBE_SETTINGS["narator cerita"])
    rate = max(-30, min(30, tr + vr))
    pitch = max(-10, min(10, tp + vp))

    # Break by paragraph/sentence to reduce the chance of a provider request
    # failing on longer narration. A small pause is retained between chunks.
    parts = re.split(r'(?<=[.!?。])\s+|\n{2,}', text)
    chunks, current = [], ""
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if len(current) + len(part) + 1 > 1800 and current:
            chunks.append(current)
            current = part
        else:
            current = (current + " " + part).strip()
    if current:
        chunks.append(current)

    output = io.BytesIO()
    try:
        for i, part in enumerate(chunks):
            communicate = edge_tts.Communicate(
                text=part,
                voice=voice,
                rate=f"{rate:+d}%",
                pitch=f"{pitch:+d}Hz",
            )
            async for item in communicate.stream():
                if item["type"] == "audio":
                    output.write(item["data"])
    except Exception:
        raise HTTPException(502, "Layanan suara sedang tidak merespons. Coba lagi beberapa saat.")
    if not output.tell():
        raise HTTPException(502, "Audio tidak berhasil dibuat.")
    output.seek(0)
    return StreamingResponse(
        output,
        media_type="audio/mpeg",
        headers={"Content-Disposition": 'attachment; filename="suarakita.mp3"'}
    )

app.mount("/", StaticFiles(directory="static", html=True), name="static")
