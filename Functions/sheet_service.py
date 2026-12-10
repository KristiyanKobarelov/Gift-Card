import json
import os
import gspread
from google.oauth2.service_account import Credentials

def load_config(config_path: str = "config.json") -> dict:
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Липсва {config_path}. Създай го в root папката.")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

def get_google_sheet(config: dict):
    creds_file = config.get("credentials_file", "credentials.json")
    if not os.path.exists(creds_file):
        raise FileNotFoundError(f"Не намирам {creds_file}. (трябва да е локално и в .gitignore)")

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = Credentials.from_service_account_file(creds_file, scopes=scopes)
    client = gspread.authorize(creds)

    spreadsheet_id = config.get("spreadsheet_id")
    if not spreadsheet_id:
        raise ValueError("В config.json липсва spreadsheet_id.")

    sh = client.open_by_key(spreadsheet_id)

    # Показваме всички табове (много помага)
    worksheets = sh.worksheets()
    names = [ws.title for ws in worksheets]
    print("[sheet_service] Worksheets:", names)

    wanted = (config.get("worksheet_name") or "").strip()
    if wanted:
        try:
            return sh.worksheet(wanted)
        except Exception:
            print(f"[sheet_service] WARNING: няма таб '{wanted}'. Ползвам първия: '{worksheets[0].title}'")

    # fallback: първият таб
    return worksheets[0]