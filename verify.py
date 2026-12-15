"""Run without pip, Docker, physical sensors or Internet access."""
from pathlib import Path
import os,subprocess,sys
root=Path(__file__).resolve().parent
env={**os.environ,'PYTHONPATH':str(root/'edge')}
for args in [['-m','unittest','discover','-s','tests','-v'],['edge/replay.py'],['edge/loopback.py']]:
    subprocess.run([sys.executable,*args],env=env,cwd=root,check=True)
