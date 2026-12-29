#!/usr/bin/env python3
"""PreToolUse: segunda capa, no barrera. Filtra errores, no a un atacante: siempre habrá un comando que lo evite.
Las barreras reales son que ni las claves ni la reserva estén en este equipo."""
import json, re, sys
WRITE = {"Edit", "Write", "NotebookEdit"}
PROTECTED = r"config/|risk_policy|\.claude/(hooks|settings)"
READ_ONLY = re.compile(r"^\s*(cat|head|tail|grep|ls|sha256sum|git (diff|log|show|status))\b(?!.*--output)[^;&|><`$\n]*$")
ANY = [
    (r"data/?$|data/\*|data/hold|holdout", "la reserva solo la abre el script de promoción"),
    (r"(^|[\s/'\"=])\.env(\.|\b)|(^|[\s/'\"=])secrets(/|\b)|id_ed25519|id_rsa|\.sig\b", "ruta con secretos o firmas"),
]
NET = r"/order\b|batchOrders|sendorder|/trade/order|/withdraw|/transfer|placeOrder|create_order"
def check(tool, inp):
    text = (inp.get("command") if tool == "Bash" else " ".join(str(inp.get(k, "")) for k in ("file_path", "path", "glob", "notebook_path")).strip()) or ""
    for rx, why in ANY:
        if re.search(rx, text): return why
    if tool in WRITE and re.search(PROTECTED, text): return "política, hooks y permisos los edita una persona"
    if tool == "Bash":
        if re.search(PROTECTED, text) and not READ_ONLY.match(text): return "por Bash, política, hooks y permisos son de solo lectura"
        if re.search(NET, text) and re.search(r"https?://|curl|wget", text): return "endpoint de órdenes o retiros"
if __name__ == "__main__":
    try:
        e = json.load(sys.stdin); why = check(e["tool_name"], e.get("tool_input", {}))
    except Exception as x: why = f"entrada inválida ({x})"      # falla cerrado
    if why: print(f"Bloqueado: {why}", file=sys.stderr); sys.exit(2)
