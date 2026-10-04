import aiofiles

from fastapi import FastAPI, UploadFile, File

import os

app = FastAPI()

# Создаем директорию для файлов, если её нет
if not os.path.exists("files"):
    os.makedirs("files")


@app.post("/uploadfile_async_save/")
async def create_upload_file_async_save(file: UploadFile = File(...)):
    """
    Асинхронно сохраняет загруженный файл на диск, читая его по частям.
    """
    # В реальном приложении всегда следует санировать file.filename
    # или генерировать уникальное имя.
    file_location = f"files/{file.filename}"

    try:
        # Открываем файл асинхронно с помощью aiofiles
        async with aiofiles.open(file_location, "wb") as out_file:
            # Читаем файл по частям (чанками), например, по 1 МБ
            chunk_size = 1024 * 1024
            while content := await file.read(
                chunk_size
            ):  # Асинхронное чтение из UploadFile
                await out_file.write(content)  # Асинхронная запись чанка в файл

        return {"info": f"file '{file.filename}' saved at '{file_location}'"}
    except Exception as e:
        return {"error": f"Could not save file: {e}"}


@app.post("/uploadfile/")
async def create_upload_file(file: UploadFile = File(...)):
    """
    Принимает загруженный файл и возвращает его имя и тип содержимого.
    """
    return {"filename": file.filename, "content_type": file.content_type}


@app.post("/read_chunks/")
async def read_file_chunks(file: UploadFile = File(...)):
    """
    Читает загруженный файл по частям и подсчитывает его общий размер.
    """
    total_bytes = 0
    chunk_size = 1024 * 1024  # Читаем по 1 МБ за раз

    while True:
        # Асинхронно читаем следующую порцию данных
        chunk = await file.read(chunk_size)
        if not chunk:  # Если chunk пустой, значит, файл прочитан до конца
            break

        # Обработка каждого чанка, например, запись в другое место или подсчет размера
        total_bytes += len(chunk)
        print(f"Received chunk of {len(chunk)} bytes")

    return {
        "message": f"File '{file.filename}' processed. Total size: {total_bytes} bytes."
    }
