from os import makedirs

PROMPT = "[SUBJECT] off-center, eye-level, soft light from left, blurred foreground, bent red paperclip low-left"
DETAIL = "bent red paperclip, only red thing"

makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(PROMPT + "\n" + DETAIL + "\n")
handle.close()
