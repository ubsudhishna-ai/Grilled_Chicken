import base64

# The new script.js content (base64 encoded)
B64_CONTENT = ""

with open(r'c:\Projects\Grilled_Chicken\script.js', 'w', encoding='utf-8') as f:
    f.write(base64.b64decode(B64_CONTENT).decode('utf-8'))
print('script.js written successfully!')