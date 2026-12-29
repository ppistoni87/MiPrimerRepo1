#!/usr/bin/env python3
"""PreToolUse: segunda capa, no barrera. La barrera real es que Claude no tenga claves ni ruta al motor."""
import json, re, sys
BLOCK = [
    (r"config/risk_policy\.toml", {"Edit", "Write", "NotebookEdit"}, "la política de riesgo la edita una persona"),
    (r"(risk_policy\.toml)", {"Bash"}, None),
    (r"data/holdout", {"Read", "Grep", "Glob", "Bash", "Edit", "Write"}, "la reserva solo la abre el script de promoción"),
    (r"(^|[\s/'\"=])\.env(\.|\b)|/secrets/|id_ed25519|id_rsa", None, "ruta con secretos"),
    (r"/fapi/v\d+/order|/api/v5/trade/|/v5/order/|/withdraw|placeOrder|/exchange\b.*\"order\"", {"Bash"}, "endpoint de órdenes o retiros"),
]
READ_ONLY = re.compile(r"^\s*(cat|head|tail|grep|sha256sum|git (diff|log|show))\b[^;&|><`$]*$")
def check(tool, inp):
    text = inp.get("command") if tool == "Bash" else " ".join(str(inp.get(k, "")) for k in ("file_path", "path", "pattern", "glob", "notebook_path"))
    for rx, tools, why in BLOCK:
        if (tools is None or tool in tools) and re.search(rx, text or ""):
            if why is None:
                if READ_ONLY.match(text): continue
                why = "por Bash, la política de riesgo es de solo lectura"
            return why
if __name__ == "__main__":
    try:
        e = json.load(sys.stdin); why = check(e["tool_name"], e.get("tool_input", {}))
    except Exception as x: why = f"entrada inválida ({x})"      # falla cerrado
    if why: print(f"Bloqueado: {why}", file=sys.stderr); sys.exit(2)
