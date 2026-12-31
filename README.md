
# MetriCheck (Statera)
### AI-Powered Packaged Commodity Compliance Verification

MetriCheck (Statera) is an AI-powered web application developed solely by **Ashutosh Shukla** to automate the verification of packaged commodity labels against India's Legal Metrology (Packaged Commodities) Rules, 2011.

The application uses OCR, image processing, and automated rule-based validation to identify missing or incorrect mandatory declarations on product packaging.

## 👨‍💻 Developer

**Ashutosh Shukla**

- GitHub: [@ashushukla1331-svg](https://github.com/ashushukla1331-svg)

## ✨ Features

- **Product Label Upload:** Upload images of packaged commodity labels for verification.
- **Image Preprocessing:** Uses OpenCV to improve image quality before text extraction.
- **OCR-Based Text Extraction:** Uses PaddleOCR to extract text from product labels.
- **Declaration Extraction:** Identifies important product declarations, including manufacturer details, net quantity, and MRP.
- **Automated Compliance Checking:** Evaluates extracted declarations against predefined Legal Metrology rules.
- **Compliance Reports:** Displays verification results and detected violations.
- **History Tracking:** Maintains records of previously analyzed product labels.
- **Analytics Dashboard:** Provides visual insights into compliance results.

## ⚙️ How It Works

1. Upload a packaged product label image.
2. OpenCV preprocesses the image.
3. PaddleOCR extracts text from the label.
4. The application identifies mandatory declarations.
5. A rule-based engine checks the declarations against applicable compliance requirements.
6. Results are displayed through the dashboard, history, and reports.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Next.js 14, React, Tailwind CSS, Recharts |
| Backend API | Flask, SQLAlchemy, SQLite |
| OCR Service | FastAPI, OpenCV, PaddleOCR |
| Programming Languages | Python, JavaScript |
| Database | SQLite |

## 📁 Project Structure

```text
MetriCheck/
│
├── Backend/
│   ├── app.py
│   ├── seed_rules.py
│   └── requirements.txt
│
└── statera-legalmet-project/
    ├── backend/
    │   ├── main.py
    │   └── requirements.txt
    │
    ├── package.json
    └── ...
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Node.js 18 or higher
- npm
- Git

### 1. Clone the Repository

```powershell
git clone https://github.com/ashushukla1331-svg/MetriCheck.git
cd MetriCheck
```

### 2. Start the Compliance API

Open the first PowerShell terminal:

```powershell
cd Backend
pip install -r requirements.txt
python seed_rules.py
python app.py
```

The compliance API runs on port `5000`.

### 3. Start the OCR Service

Open the second PowerShell terminal from the repository root:

```powershell
cd statera-legalmet-project/backend
pip install -r requirements.txt
pip install paddleocr paddlepaddle
python -m uvicorn main:app --port 8000
```

The OCR service runs on port `8000`.

### 4. Start the Frontend

Open the third PowerShell terminal from the repository root:

```powershell
cd statera-legalmet-project
npm install
npm run dev
```

Access the application at:

http://localhost:3000

## 📝 OCR Fallback

If the OCR engine is unavailable, the application can fall back to sample label text for demonstration and testing purposes.

## 🔮 Future Enhancements

- Violation highlighting directly on uploaded product label images.
- Automated font-size verification.
- Package dimension validation.
- YOLOv8-based object detection.
- Retrieval-Augmented Generation (RAG) for intelligent legal rule retrieval.
- Enhanced compliance analytics and reporting.

## 📚 Legal References

- Department of Consumer Affairs, Government of India.
- Legal Metrology (Packaged Commodities) Rules, 2011.
- Bureau of Indian Standards (BIS).

## 👨‍💻 Author

**Ashutosh Shukla**

GitHub: [ashushukla1331-svg](https://github.com/ashushukla1331-svg)

---

*MetriCheck (Statera) — Simplifying packaged commodity compliance through intelligent automation.*
