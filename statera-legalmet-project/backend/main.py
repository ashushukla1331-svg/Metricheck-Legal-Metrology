from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.staticfiles import StaticFiles
from services.image_processing import process_image, STATIC_DIR
from services.ocr import run_ocr

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Statera / LegalMet Inspection Backend",
    description="OpenCV Image Preprocessing + PaddleOCR Text Extraction Backend",
    version="0.3.0",
)

# Configure CORS for local Next.js frontend (allow localhost and LAN devices)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files directory for browser image viewing
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def read_root():
    return {"message": " Backend Running"}


@app.post("/inspection/process-image")
async def process_image_endpoint(file: UploadFile = File(...)):
    """
    Accepts an uploaded image file, processes it with OpenCV
    (resizing, grayscale, Gaussian noise reduction), saves the result,
    and returns image metadata along with the static URL for viewing.
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{file.content_type}'. Please upload an image file (JPEG, PNG, WEBP).",
        )

    try:
        file_bytes = await file.read()
        if len(file_bytes) == 0:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")

        result = process_image(file_bytes, file.filename or "uploaded_image.jpg")
        return result
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image processing failed: {str(e)}")


@app.post("/inspection/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    """
    Accepts an uploaded product/package image file, passes it through the
    OpenCV preprocessing pipeline, runs PaddleOCR on the processed image,
    and returns the detected text, line breakdown, confidence scores,
    and image URLs.
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{file.content_type}'. Please upload an image file (JPEG, PNG, WEBP).",
        )

    try:
        file_bytes = await file.read()
        if len(file_bytes) == 0:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")

        # 1. OpenCV Preprocessing
        proc_result = process_image(file_bytes, file.filename or "uploaded_image.jpg")
        processed_image_path = proc_result["processed_image"]["path"]

        # 2. PaddleOCR Text Extraction
        ocr_result = run_ocr(processed_image_path)

        return {
            "success": True,
            "text": ocr_result["text"],
            "ocr_details": ocr_result["details"],
            "total_lines_detected": ocr_result["total_lines_detected"],
            "original_image": proc_result["original_image"],
            "processed_image": {
                "filename": proc_result["processed_image"]["filename"],
                "width": proc_result["processed_image"]["width"],
                "height": proc_result["processed_image"]["height"],
                "url": proc_result["processed_image"]["url"],
            },
        }
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR inspection failed: {str(e)}")
