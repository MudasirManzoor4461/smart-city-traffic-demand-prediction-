"""
Run this ONCE in the same folder as app.py and ui_style.py:

    python patch_app.py

It makes a backup (app_backup.py) and then applies 3 edits to app.py:
  1. calls inject_modern_css(theme)  -> modern UI
  2. adds stream_ai_answer()         -> streaming helper
  3. swaps the AI chat block         -> fast streaming answers
Nothing else in app.py is touched.
"""

import re
import shutil
import sys
from pathlib import Path

APP = Path("app.py")

if not APP.exists():
    sys.exit("app.py not found. Run this script inside the folder that contains app.py")

source = APP.read_text(encoding="utf-8").replace("\r\n", "\n")

if "inject_modern_css(theme)" in source or "stream_ai_answer" in source:
    sys.exit("app.py is already patched. Nothing to do.")

shutil.copy(APP, "app_backup.py")

# ---------- 0. import line (in case it is missing) ----------
if "from ui_style import inject_modern_css" not in source:
    source = "from ui_style import inject_modern_css\n" + source

# ---------- 1. apply modern CSS after the old CSS blocks ----------
anchor = "# API HELPERS\n"
if anchor not in source:
    sys.exit("Could not find the '# API HELPERS' marker in app.py")
source = source.replace(
    anchor,
    "inject_modern_css(theme)\n\n\n" + anchor,
    1,
)

# ---------- 2. streaming helper ----------
helper = '''def stream_ai_answer(payload):

    try:

        with requests.post(
            f"{API_URL}/ai/chat-stream",
            json=payload,
            stream=True,
            timeout=190
        ) as r:

            r.raise_for_status()
            r.encoding = "utf-8"

            for chunk in r.iter_content(
                chunk_size=None,
                decode_unicode=True
            ):

                if chunk:
                    yield chunk

    except requests.exceptions.RequestException as error:

        yield f"⚠️ Backend error: {error}"


'''
marker = "def post_api_data(endpoint, payload):"
if marker not in source:
    sys.exit("Could not find post_api_data() in app.py")
source = source.replace(marker, helper + marker, 1)

# ---------- 3. replace the assistant chat block ----------
pattern = re.compile(
    r' {12}with st\.chat_message\("assistant"\):\n'
    r' {16}with st\.spinner.*?(?=\n {8}# Chat actions)',
    re.DOTALL,
)

new_block = (
    '            with st.chat_message("assistant"):\n'
    '                answer = st.write_stream(\n'
    '                    stream_ai_answer(payload)\n'
    '                )\n'
    '\n'
    '            st.session_state.ai_chat_history.append(\n'
    '                {\n'
    '                    "role": "assistant",\n'
    '                    "content": answer\n'
    '                }\n'
    '            )\n'
)

source, count = pattern.subn(lambda m: new_block, source, count=1)
if count != 1:
    sys.exit("Could not find the AI chat block. Please send me your app.py again.")

APP.write_text(source, encoding="utf-8")
print("Done! app.py updated. Backup saved as app_backup.py")