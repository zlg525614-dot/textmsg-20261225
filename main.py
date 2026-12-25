# One Sentence: The Text Message You Wish You Had Sent (make.fun entry)
import os
line = "I didn't ignore you on purpose; I just replied in my head four days ago, convinced myself that counted, and moved on with my life."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
# final line, within the 200-char limit
