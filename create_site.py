# create_site.py
import os

# مسیر فایل HTML
file_path = os.path.join(os.getcwd(), "index.html")

# محتوای HTML
html_content = """<!doctype html>
<html lang="fa">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>سایت من</title>
  <style>
    body { font-family: Arial, sans-serif; padding: 20px; background: #f6f8fb; }
    h1 { color: #0e1838; }
    p { color: #616f8f; line-height: 1.6; }
  </style>
</head>
<body>
  <h1>سلام! 😎</h1>
  <p>این سایت با پایتون ساخته شد و آماده Firebase Hosting است.</p>
</body>
</html>
"""

# نوشتن فایل
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"فایل index.html ساخته شد در مسیر: {file_path}")
