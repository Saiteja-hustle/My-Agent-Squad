import json, os, subprocess, sys

# Your Apps Script web app URL and key. Keep real values out of git.
URL = os.environ.get("SHEET_URL", "https://script.google.com/macros/s/DEPLOYMENT_ID/exec")
KEY = os.environ.get("SHEET_KEY", "YOUR_KEY")

def call(**params):
    params["key"] = KEY
    # curl uses the Mac's own certificates; Python's urllib failed with an SSL error here
    cmd = ["curl", "-sS", "-L", "--max-time", "60", "-G", URL]
    for name, value in params.items():
        cmd += ["--data-urlencode", name + "=" + value]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("request failed: " + r.stderr.strip())
    return r.stdout

if sys.argv[1:2] == ["read"]:
    text = call(action="read")
    if not text.startswith("["):
        sys.exit("read failed: update the Apps Script deployment")
    for row in json.loads(text):
        print(" | ".join(row))
elif sys.argv[1:2] == ["add"] and len(sys.argv) == 8:
    reply = call(action="add", row=json.dumps(sys.argv[2:]))
    if reply.strip() != "added":
        sys.exit("add failed: " + reply[:100])
    print("ok")
else:
    sys.exit("usage: sheet.py read | add DATE DAY EXERCISE SETS WEIGHT NOTES")
