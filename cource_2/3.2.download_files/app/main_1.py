import os

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Абсолютный путь к директории, из которой разрешено отдавать файлы.
BASE_DIR = os.path.abspath("files")


os.makedirs(BASE_DIR, exist_ok=True)

# Создаём тестовый файл внутри files/
example_path = os.path.join(BASE_DIR, "example.txt")
with open(example_path, "w", encoding="utf-8") as f:
    f.write("Это тестовый документ в формате TXT.\n")
    f.write("Он предназначен для демонстрации работы FileResponse.\n")


@app.get("/download/{file_name}", response_class=FileResponse)
async def download_file(file_name: str):
    """
    Отдает файл из директории 'files' клиенту.
    Защищает от path traversal (../, абсолютные пути, и т.п.).
    """

    # Собираем путь из BASE_DIR и имени файла.
    joined = os.path.join(BASE_DIR, file_name)

    # Приводим к абсолютному пути. Это "схлопывает" ../ и ./
    candidate = os.path.abspath(joined)

    # Проверяем, что итоговый путь находится ВНУТРИ BASE_DIR.
    try:
        if os.path.commonpath([BASE_DIR, candidate]) != BASE_DIR:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file path."
            )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file path."
        )

    # Проверяем, что файл существует и что это именно файл (не директория).
    if not os.path.exists(candidate) or not os.path.isfile(candidate):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="File not found."
        )

    # Отдаём файл.
    return FileResponse(path=candidate, filename=os.path.basename(candidate))
