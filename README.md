# Professional Certificate Generator

A Python script that generates high-quality, professional certificates using HTML/CSS rendered to images via Playwright.

## Features

- ✨ **Professional quality** - Crisp, high-resolution text rendering
- 🎨 **Beautiful typography** - Uses Google Fonts for elegant appearance
- 📝 **Fully customizable** - Dynamic name, course, and date
- 🖼️ **High-quality output** - 2x device scale factor for retina displays
- 🚀 **Simple to use** - Easy command-line interface
- ⚡ **Fast and efficient** - Headless browser rendering

## Why HTML/CSS Approach?

Unlike simple image overlay methods, this approach:
- Renders text with perfect clarity (no pixelation)
- Provides complete control over typography and layout
- Allows easy customization via CSS
- Produces professional, print-ready certificates

## Installation

1. Install dependencies:

```bash
pip install playwright --break-system-packages
```

2. Install Chromium browser:

```bash
python3 -m playwright install chromium
```

Or use the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

## Usage

### Command Line

Generate a certificate with just a name:

```bash
python3 generate_certificate_html.py "John Doe"
```

Generate with custom course name:

```bash
python3 generate_certificate_html.py "Jane Smith" "MACHINE LEARNING"
```

Generate with custom course name and date:

```bash
python3 generate_certificate_html.py "Alex Johnson" "DATA SCIENCE" "October 18, 2025"
```

### As a Python Module

```python
import asyncio
from generate_certificate_html import generate_certificate

# Simple usage
asyncio.run(generate_certificate("Student Name"))

# With all parameters
asyncio.run(generate_certificate(
    name="Student Name",
    course_name="AUTONOMOUS VEHICLES",
    date_of_completion="October 18, 2025",
    output_filename="custom_certificate.png"
))
```

### Batch Generation

See `example_html.py` for how to generate multiple certificates at once:

```bash
python3 example_html.py
```

## Output

Certificates are saved as high-quality PNG files with the naming format: `certificate_{name}_html.png`

The generated certificates include:
- Professional Robolearn branding and background
- Student name (prominently displayed with elegant serif font)
- Course name and detailed description
- Course curriculum with bullet points
- Date of completion
- Issuing organization (ROBOLEARNINDIA LLP)
- Official signature and recognition logos

## Customization

### Modify Text Positioning

Edit the CSS in `generate_certificate_html.py`:

```python
.content {
    position: absolute;
    top: 900px;  # Adjust vertical position
    width: 1600px;  # Adjust content width
}
```

### Change Fonts

Update the Google Fonts import:

```css
@import url('https://fonts.googleapis.com/css2?family=YourFont&display=swap');
```

Then update font-family in the relevant CSS classes.

### Adjust Colors

Modify color values in the CSS:

```css
color: #1a1a1a;  # Change text color
```

### Change Image Quality

In the generate_certificate function:

```python
device_scale_factor=2  # Increase for higher quality (1-3)
```

## Technical Details

- **Dimensions**: 1754x2480 pixels (A4 portrait at 150 DPI)
- **Rendering**: Playwright Chromium headless browser
- **Fonts**: Cormorant Garamond (serif) and Montserrat (sans-serif)
- **Output**: PNG with 2x device scale factor (retina quality)

## File Structure

```
certificates/
├── base.jpeg                      # Base certificate template background
├── generate_certificate_html.py   # Main HTML-based generator (recommended)
├── example_html.py                # Example usage script
├── setup.sh                       # Easy setup script
├── requirements_html.txt          # Python dependencies
└── README.md                      # This file
```

## Troubleshooting

### Fonts not loading

If Google Fonts don't load, ensure you have an internet connection during certificate generation. The script waits for networkidle to ensure fonts are loaded.

### Background image not showing

The script embeds the base.jpeg as a base64 data URL, so no external file access is needed.

### Low quality output

Increase the `device_scale_factor` in the generate_certificate function (currently set to 2).

## Requirements

- Python 3.7+
- Playwright
- Chromium browser (installed via Playwright)
- Base certificate template (`base.jpeg`)

## License

Free to use for educational and personal purposes.

---

## Example Output

The certificates feature:
- Clean, professional layout
- High-contrast, readable text
- Beautiful typography with serif and sans-serif fonts
- Official branding and recognition logos
- Customizable course details
- Professional signature section

Perfect for:
- Course completions
- Training programs
- Workshops and bootcamps
- Educational achievements
