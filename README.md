# Bike Prediction / Viewer

This small Streamlit app lists bikes from `bikes.csv` and lets you compare models by brand.

How to run (PowerShell, Windows):

1. Create and activate a virtual environment (if you don't already have one):

```powershell
python -m venv venv
; .\venv\Scripts\Activate.ps1
```

If your PowerShell prevents running scripts, run (as Administrator) once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app with Streamlit:

```powershell
streamlit run app.py
```

Open the URL shown in the terminal (usually http://localhost:8501).

Notes:
- Ensure `bikes.csv` is in the same folder as `app.py` (it already is).
- If you already have a virtual environment in `venv`, activate it instead of creating a new one.
