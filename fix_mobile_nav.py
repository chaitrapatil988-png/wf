import os
import glob
import re

for file_path in glob.glob('*.html'):
    if file_path == '404.html': continue
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix mobile menu Create Account
    content = re.sub(
        r'<a href="404\.html"([^>]*>📝 Create Account</a>)',
        r'<a href="register.html"\1',
        content
    )
    
    # Fix mobile menu Donate Now
    content = re.sub(
        r'<a href="404\.html"([^>]*>💖 Donate Now →</a>)',
        r'<a href="donate.html"\1',
        content
    )
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated links in mobile menu")
