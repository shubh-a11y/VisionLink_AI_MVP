# 👁️ VisionLink AI MVP

Automated Screening for Diabetic Retinopathy & Glaucoma using Azure Custom Vision AI.

## Features

- Upload fundus images for automated analysis
- AI-powered detection of eye conditions including:
  - Diabetic Retinopathy
  - Glaucoma
  - Normal/Healthy retina
- Detailed clinical insights and recommendations
- Powered by Azure Custom Vision

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Azure Custom Vision account with trained model
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd VisionLink_AI_MVP
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy the `.env.example` file to `.env`:
     ```bash
     # On Windows
     copy .env.example .env
     
     # On macOS/Linux
     cp .env.example .env
     ```
   - Open `.env` and add your Azure Custom Vision credentials:
     ```
     ENDPOINT=your_azure_custom_vision_endpoint_here
     PREDICTION_KEY=your_azure_prediction_key_here
     ```

### Running the Application

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Usage

1. Upload a fundus image (JPG, PNG, or JPEG format)
2. Click "Analyze Risk" to get AI predictions
3. Review the results and clinical recommendations

## Project Structure

```
VisionLink_AI_MVP/
├── app.py                      # Main Streamlit application
├── organize_all_diseases.py    # Data organization script
├── quick_copy.py              # Utility script
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in git)
├── .env.example              # Template for environment variables
├── .gitignore                # Git ignore rules
├── data/                     # Training datasets (not in git)
└── image_data/               # Image datasets (not in git)
```

## Security Notes

- Never commit your `.env` file to version control
- The `.gitignore` file is configured to exclude sensitive data
- Keep your Azure credentials secure and rotate them regularly

## License

[Add your license here]

## Contact

[Add your contact information here]
