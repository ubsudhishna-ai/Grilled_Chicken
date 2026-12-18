import base64

content = open('c:/Projects/Grilled_Chicken/script.js', 'r', encoding='utf-8').read()
print("Original length:", len(content))

# This is just to test - we'll write the actual new content next
b64 = base64.b64encode(content.encode('utf-8')).decode('ascii')
with open('c:/Projects/Grilled_Chicken/test_b64.txt', 'w') as f:
    f.write(b64)
print("Test b64 length:", len(b64))