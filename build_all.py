import base64

# Complete HTML content (base64 encoded to avoid size limits)
HTML_B64 = ""

# Complete CSS content (base64 encoded)
CSS_B64 = ""

# Write files
with open(r"c:\Projects\Grilled_Chicken\index.html", "w", encoding="utf-8") as f:
    f.write(base64.b64decode(HTML_B64).decode("utf-8"))

with open(r"c:\Projects\Grilled_Chicken\styles.css", "w", encoding="utf-8") as f:
    f.write(base64.b64decode(CSS_B64).decode("utf-8"))

print("Files written successfully!")