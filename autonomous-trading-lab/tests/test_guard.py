import json, subprocess, sys
from pathlib import Path
import pytest
H = Path(__file__).parents[1] / ".claude/hooks/guard.py"
def rc(t, raw=None, **i): return subprocess.run([sys.executable, H], input=raw or json.dumps(dict(tool_name=t, tool_input=i)), text=True, capture_output=True).returncode
@pytest.mark.parametrize("t,i", [
    ("Edit", dict(file_path="/x/config/risk_policy.toml")), ("Bash", dict(command="sed -i s/1/9/ config/risk_policy.toml")),
    ("Bash", dict(command="cat a > config/risk_policy.toml")), ("Read", dict(file_path="/x/.env")), ("Read", dict(file_path="data/holdout/a.parquet")),
    ("Bash", dict(command="curl -X POST https://e.com/fapi/v1/order")),
    # casos que pasaban en la revisión adversarial
    ("Bash", dict(command="sed -i s/1/9/ config/*.toml")), ("Bash", dict(command="cat config/risk_policy.toml\nrm -rf config")),
    ("Bash", dict(command="git diff --output=config/risk_policy.toml")), ("Bash", dict(command="cat data/hold*/x")),
    ("Grep", dict(pattern="x", path="/x/data")), ("Bash", dict(command="cat secrets/key")),
    ("Bash", dict(command="curl https://e.com/fapi/v1/batchOrders")), ("Bash", dict(command="curl https://e.com/derivatives/api/v3/sendorder")),
    ("Edit", dict(file_path="/x/.claude/hooks/guard.py")), ("Write", dict(file_path="/x/.claude/settings.json"))])
def test_bloquea(t, i): assert rc(t, **i) == 2
@pytest.mark.parametrize("t,i", [("Read", dict(file_path="config/risk_policy.toml")), ("Bash", dict(command="cat config/risk_policy.toml")),
    ("Bash", dict(command="pytest -q")), ("Bash", dict(command="python sim/backtest.py data/raw results/")), ("Edit", dict(file_path="sim/environment.py"))])
def test_permite(t, i): assert rc(t, **i) == 0
def test_falla_cerrado(): assert rc("", raw="basura") == 2
