"""Replaces the focused field's content in the mobile browser: tap the field first.
The text is inserted as is, so accents and symbols survive. "" empties the field.
Usage: python3 scripts/web/type.py "text"
       python3 scripts/web/type.py --secret email|password
The --secret form types a login given to the run as a GitHub secret (WEB_LOGIN_EMAIL /
WEB_LOGIN_PASSWORD) without the agent ever seeing it. It is never printed."""

import os
import sys

from browser import call

if len(sys.argv) >= 3 and sys.argv[1] == "--secret":
    name = {"email": "WEB_LOGIN_EMAIL", "password": "WEB_LOGIN_PASSWORD"}.get(sys.argv[2])
    value = os.environ.get(name or "", "")
    if not value:
        print("failed: no such secret for this run")
        sys.exit(0)
    text = value
else:
    text = sys.argv[1]

r = call("type", text)
if r.get("error"):
    print("failed: " + ("could not type" if len(sys.argv) >= 3 else r["error"]))
elif not r.get("focused"):
    print("failed: no field has the focus, tap the field first")
else:
    print("typed: check it on the next screenshot")
