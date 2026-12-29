from pathlib import Path
import os, subprocess
root = Path(__file__).resolve().parent
app = root / "applications" / "cerny"
env = os.environ.copy()
env["LEAN_PATH"] = os.pathsep.join([str(root), str(app), env.get("LEAN_PATH", "")])
modules = [(root, "UniversalLeafClosure"), (root, "UniversalLeafTransfer"), (app, "CernyMidpoint"), (app, "CernyOperator"), (app, "CernyOperatorRoute"), (app, "CernyWitnessBundle48")]
for folder, name in modules:
    subprocess.run(["lean", "--trust=0", "-M", "2048", "-j", "1", "--root=" + str(folder), "-o", str(folder / (name + ".olean")), str(folder / (name + ".lean"))], env=env, check=True)
