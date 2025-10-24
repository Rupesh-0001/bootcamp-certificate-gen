# Quick Start Guide

## 🚀 Generate Your First Certificate (3 Simple Steps)

### Step 1: Already Done! ✅
All dependencies are already installed:
- ✅ Playwright installed
- ✅ Chromium browser installed
- ✅ Ready to use!

### Step 2: Generate a Certificate

```bash
python3 generate_certificate_html.py "Your Name"
```

### Step 3: Find Your Certificate

Look for `certificate_Your_Name_html.png` in this directory!

---

## 📝 More Examples

### Custom Course Name
```bash
python3 generate_certificate_html.py "John Doe" "MACHINE LEARNING"
```

### Custom Course and Date
```bash
python3 generate_certificate_html.py "Jane Smith" "DATA SCIENCE" "October 20, 2025"
```

### Batch Generation
Edit `example_html.py` with your student names and run:
```bash
python3 example_html.py
```

---

## 🎨 Customize Your Certificates

Open `generate_certificate_html.py` and modify:

**Change text position:**
```python
top: 900px  # Move content up/down
```

**Change fonts:**
```css
font-family: 'YourFont', serif;
```

**Change colors:**
```css
color: #yourcolor;
```

---

## 💡 Pro Tips

1. **High Resolution**: Certificates are generated at 2x scale for print quality
2. **Web Fonts**: Uses Google Fonts for beautiful typography
3. **Flexible Layout**: CSS-based for easy customization
4. **Fast**: Generates certificates in ~2-3 seconds each
5. **Batch Ready**: Use the example script for multiple certificates

---

## 🆘 Need Help?

Check the full `README.md` for detailed documentation.

**Common Issues:**
- If fonts look wrong → Check internet connection (Google Fonts)
- If background missing → base.jpeg file must be in same directory
- If slow → First run downloads fonts, subsequent runs are faster

---

## ✨ What Makes This Special?

Unlike simple image overlay tools, this uses:
- **HTML/CSS Rendering** → Crystal clear text
- **Headless Browser** → Professional quality
- **Google Fonts** → Beautiful typography
- **High DPI** → Print-ready output

**Result:** Professional certificates that look amazing both on screen and printed!

