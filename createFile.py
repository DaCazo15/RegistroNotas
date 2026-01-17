from pathlib import Path
import os

onedrive = os.environ.get("OneDrive")
def create_rout():
    if onedrive: return Path(onedrive) / "Desktop" / "Mr.Notas_Excel"
    else: return Path.home() / "Desktop" / "Mr.Notas_Excel"

