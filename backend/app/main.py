import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import UploadFile, File

from app.rag.ingest import ingest_pdf
from app.agents.qa_agent import ask_question


# -----------------------------------
# FastAPI app
# -----------------------------------
app = FastAPI()


# -----------------------------------
# CORS
# -----------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------
# Home route
# -----------------------------------
@app.get("/")
def home():

    return {
        "message": "OmniMind AI Backend Running"
    }


# -----------------------------------
# Upload PDF
# -----------------------------------
@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    # Create uploads folder
    os.makedirs(
        "./uploads",
        exist_ok=True
    )

    # Delete old PDFs
    for old_file in os.listdir("./uploads"):

        old_path = os.path.join(
            "./uploads",
            old_file
        )

        os.remove(old_path)

    # Save new PDF
    save_path = f"./uploads/{file.filename}"

    with open(save_path, "wb") as f:

        content = await file.read()

        f.write(content)

    # Ingest PDF
    result = ingest_pdf(
        save_path,
        file.filename
    )

    return {
        "message": result
    }


# -----------------------------------
# Ask Question
# -----------------------------------
@app.get("/ask")
def ask(query: str):

    result = ask_question(query)

    return result