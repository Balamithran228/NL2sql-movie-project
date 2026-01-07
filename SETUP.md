# Setup & Installation Guide

Follow these steps to set up the Movie Data Assistant on your local machine.

## 📋 Prerequisites

- **Python 3.8** or higher installed.
- A **Google Cloud Platform (GCP)** project with BigQuery enabled.
- A **Google Cloud Service Account** key (JSON format) with BigQuery Data Viewer and Job User roles.
- A **Google Gemini API Key** (from Google AI Studio).

## 📥 Installation

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <your-repo-url>
    cd <your-repo-folder>
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuration

1.  Create a `.env` file in the root directory of the project.
2.  Copy the contents from `env.example` into `.env`.
3.  Fill in the required values:

    ```ini
    # Google Gemini API Key
    GOOGLE_API_KEY=your_gemini_api_key_here

    # Path to your Google Cloud Service Account JSON key file
    # Example: ./my-project-key.json or C:/keys/my-project-key.json
    GOOGLE_APPLICATION_CREDENTIALS=./path/to/your/service-account-key.json

    # BigQuery Configuration
    PROJECT_ID=your_gcp_project_id
    DATASET_ID=your_bigquery_dataset_id
    TABLE_NAME=your_bigquery_table_name
    ```

## 🚀 Usage

1.  Ensure your virtual environment is activated.
2.  Run the application:
    ```bash
    python main1.py
    ```
3.  Start chatting!
    - Example: _"Show me the top 5 movies by rating released in 2020."_
    - Example: _"Who directed the first one?"_
    - Type `exit` or `quit` to end the session.

## ⚠️ Troubleshooting

- **Authentication Errors**: Double-check that `GOOGLE_APPLICATION_CREDENTIALS` points to a valid JSON key file and that the service account has the necessary BigQuery permissions.
- **SQL Errors**: Ensure your `TABLE_NAME`, `DATASET_ID`, and `PROJECT_ID` match your actual BigQuery setup.
