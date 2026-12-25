# Intelligent Fraud Detection API

Open the folder containing main.py in VS Code. Use Python 3.12 on Windows and run these commands in PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Open http://127.0.0.1:8000/docs and expand **POST /predict**. Choose **Try it out**, pick a sample and click **Execute**. Stop the server with Ctrl+C.

| Example | Score | Classification |
|---|---:|---|
| High risk | 0.93 | Potential fraud |
| Low risk | 0.00 | Legitimate |

The bundled Extra Trees pipeline flags scores at or above 0.34. A score is a risk indicator, not a calibrated probability. The endpoint requires numeric V1 through V28 from the anonymized dataset and a nonnegative Amount. Omit Time and Class. The dataset's original feature transformation is unavailable, so ordinary payment details alone are insufficient.

For Postman, send a POST request to http://127.0.0.1:8000/predict with a raw JSON body copied from model/example.json or model/legitimate.json. Missing or invalid fields return HTTP 422.
