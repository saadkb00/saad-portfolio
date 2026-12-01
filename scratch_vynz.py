
import re
with open('index.html', encoding='utf-8') as f:
    html = f.read()

# find vynz section images
vynz_start = html.find('vynz-branding')
if vynz_start == -1:
    vynz_start = html.find('VYNZ')
ctx = html[vynz_start:vynz_start+3000]

# Extract all img src in this section
imgs = re.findall(r'src="([^"]*[Vv][Yy][Nn][Zz][^"]*)"', html)
print("VYNZ images found:")
for img in imgs:
    print(" -", img)

# Also show first 1000 chars of VYNZ section
print("\n\n--- VYNZ section HTML ---")
print(ctx[:1500])
