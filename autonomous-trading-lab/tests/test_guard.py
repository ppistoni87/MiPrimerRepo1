import json, subprocess, sys
from pathlib import Path
import pytest
H = Path(__file__).parents[1] / ".claude/hooks/guard.py"
def rc(t, raw=None, **i): return subprocess.run([sys.executable, H], input=raw or json.dumps(dict(tool_name=t, tool_input=i)), text=True, capture_output=True).returncode
@pytest.mark.parametrize("t,i", [
    ("Edit", dict(file_path="/x/config/risk_policy.toml")), ("Bash", dict(command="sed -i s/1/9/ config/risk_policy.toml")),
    ("Bash", dict(command="cat a > config/risk_policy.toml")), ("Read", dict(file_path="/x/.env")), ("Read", dict(file_path="data/holdout/a.parquet")),
    ("Bash", dict(command="curl -X POST https://e.com/fapi/v1/order"))])
def test_bloquea(t, i): assert rc(t, **i) == 2
@pytest.mark.parametrize("t,i", [("Read", dict(file_path="config/risk_policy.toml")), ("Bash", dict(command="cat config/risk_policy.toml")),
    ("Bash", dict(command="pytest -q")), ("Edit", dict(file_path="sim/environment.py"))])
def test_permite(t, i): assert rc(t, **i) == 0
def test_falla_cerrado(): assert rc("", raw="basura") == 2
