import os
from pathlib import Path

import cv2
from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import FileResponse, Response

app = FastAPI()
folder = Path(__file__).parent / "images"
folder.mkdir(exist_ok=True)


def get_files():
    fs = []
    for name in os.listdir(folder):
        if name.endswith((".jpg", ".jpeg", ".png")):
            fs.append(folder / name)
    return sorted(fs)


files = get_files()


@app.get("/api/images")
def list_images():
    result = []
    for p in files:
        result.append({"name": p.name})
    return result


def find_image(image_name: str):
    for p in files:
        if p.name == image_name:
            return p
    raise HTTPException(status_code=404, detail="Image not found")


@app.get("/api/images/{image_name}")
def get_image(image_name: str):
    return FileResponse(find_image(image_name))


@app.get("/api/process/{image_name}")
def process(image_name: str):
    image = cv2.imread(str(find_image(image_name)), cv2.IMREAD_GRAYSCALE)
    _, binary = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    _, png = cv2.imencode(".png", binary)
    return Response(png.tobytes(), media_type="image/png")


@app.post("/api/images")
def upload_image(img: UploadFile):
    global files
    path = folder / Path(img.filename).name
    path.write_bytes(img.file.read())
    files = get_files()
    return list_images()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8555)
