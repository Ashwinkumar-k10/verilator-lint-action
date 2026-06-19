import od
import json
import subprocess
import sys

files = sys.argv[1].split()
severity = sys.argv[2]

results = {}

for f in files:
    try:
        cmd = ["verilator", "--lint-only", f]

        subprocess.run(
            cmd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        results[f] = {
            "status": "PASS"
        }

    except subprocess.CalledProcessError:
        results[f] = {
            "status": "FAIL"
        }

print(json.dumps(results, indent=2))

with open(
    os.environ["GITHUB_OUTPUT"],
    "a"
) as out:
    out.write(
        f"results={json.dumps(results)}\n"
    )
