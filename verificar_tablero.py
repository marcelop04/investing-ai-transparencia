"""Comprueba la correspondencia entre el HTML publicado y su JSON."""
import json
import re
from pathlib import Path

base = Path(__file__).resolve().parent
json_path = base / "investing_ai_transparencia.json"
tablero_path = base / "09_Tablero_Transparencia_InvestingAI.html"
contrato = json.loads(json_path.read_text(encoding="utf-8"))
pagina = tablero_path.read_text(encoding="utf-8")
match = re.search(r"const DATOS = (.*?);\s*const panel", pagina, re.S)
assert match and json.loads(match[1]) == contrato
assert not any(token in pagina for token in ("__DATA__", "__JS__", "__ESTILOS__"))
assert not re.search(r"<script[^>]+src\s*=", pagina, re.I)
assert len(contrato["fichas"]) == 7 and len(contrato["explicaciones"]) == 3
print("Tablero validado: los datos incrustados coinciden con el JSON y los recursos son locales.")
