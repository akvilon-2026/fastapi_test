
"""работа с файлами"""

from fastapi import FastAPI,File,UploadFile





app=FastAPI()


@app.post("/files")
async def upload_file(upload_file: UploadFile):
    file=upload_file.file
    filename=upload_file.filename
      


