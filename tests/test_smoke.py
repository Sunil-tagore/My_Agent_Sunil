# tests/test_smoke.py
import subprocess
import sys

def test_imports():
    import agents
    import tools
    import configs

def test_runner_exits_0():
    result = subprocess.run([sys.executable, "-m", "agents.runner", "Initial observation"], capture_output=True, text=True)
    assert result.returncode == 0
