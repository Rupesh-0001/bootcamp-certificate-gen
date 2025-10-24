#!/usr/bin/env python3
"""
Professional Certificate Generator using HTML/CSS
Creates beautiful certificates by rendering HTML to image using Playwright
"""

import asyncio
from playwright.async_api import async_playwright
from pathlib import Path
from datetime import datetime
import base64


def create_certificate_html(name: str, course_name: str, date_of_completion: str) -> str:
    """Generate HTML for the certificate with embedded CSS."""
    
    # Get the absolute path to base image and encode as base64
    base_dir = Path(__file__).parent
    base_image_path = base_dir / "base.jpeg"
    
    with open(base_image_path, 'rb') as f:
        base64_image = base64.b64encode(f.read()).decode('utf-8')
        image_data_url = f"data:image/jpeg;base64,{base64_image}"
    
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Certificate of Completion</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800;900&family=Cormorant+Garamond:wght@700;800&display=swap');
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            margin: 0;
            padding: 0;
            width: 1754px;
            height: 2480px;
            overflow: hidden;
        }}
        
        .certificate {{
            width: 1754px;
            height: 2480px;
            background-image: url('{image_data_url}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            position: relative;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 0 50px;
        }}
        
        .content {{
            position: absolute;
            top: 820px;
            width: 1600px;
            padding-left: 50px;
        }}
        
        .certification-text {{
            font-family: 'Inter', sans-serif;
            font-size: 36px;
            font-weight: 500;
            color: #2a2a2a;
            line-height: 1.8;
            margin-bottom: 40px;
        }}
        
        .recipient-name {{
            font-family: 'Inter', sans-serif;
            font-size: 50px;
            font-weight: 800;
            color: #1a1a1a;
            letter-spacing: 0.5px;
            display: inline;
            border-bottom: 2px solid #1a1a1a;
            padding-bottom: 2px;
        }}
        
        .course-name {{
            font-weight: 700;
            color: #000;
        }}
        
        .curriculum-section {{
            margin-top: 30px;
            margin-bottom: 40px;
        }}
        
        .curriculum-title {{
            font-family: 'Inter', sans-serif;
            font-size: 40px;
            font-weight: 700;
            color: #1a1a1a;
            margin-bottom: 20px;
        }}
        
        .curriculum-list {{
            font-family: 'Inter', sans-serif;
            font-size: 32px;
            font-weight: 500;
            color: #2a2a2a;
            line-height: 1.8;
            list-style: none;
            padding: 0;
        }}
        
        .curriculum-list li {{
            margin: 8px 0;
        }}
        
        .curriculum-list li::before {{
            content: "• ";
            color: #1a1a1a;
            font-weight: 800;
            display: inline-block;
            width: 1em;
        }}
        
        .footer-info {{
            font-family: 'Inter', sans-serif;
            font-size: 34px;
            font-weight: 500;
            color: #2a2a2a;
            margin-top: 30px;
            line-height: 1.5;
        }}
        
        .footer-info strong {{
            font-weight: 700;
            color: #1a1a1a;
        }}
    </style>
</head>
<body>
    <div class="certificate">
        <div class="content">
            <div class="certification-text">
                This is to certify that <span class="recipient-name">{name}</span> has successfully completed the course on <span class="course-name">{course_name}</span>. This intensive two-month course provided in-depth training in autonomous vehicle technologies, equipping them with the foundational skills to develop and optimize self-driving systems in real-world applications.
            </div>
            
            <div class="curriculum-section">
                <div class="curriculum-title">Course Curriculum Included:</div>
                <ul class="curriculum-list">
                    <li>Deep Learning & Computer Vision</li>
                    <li>Perception for Autonomous Systems</li>
                    <li>Localization, Mapping, and Sensor Fusion</li>
                    <li>Path Planning & Motion Control</li>
                </ul>
            </div>
            
            <div class="footer-info">
                <strong>Date of Completion:</strong> {date_of_completion}<br>
                <strong>Issued by:</strong> ROBOLEARNINDIA LLP
            </div>
        </div>
    </div>
</body>
</html>
    """
    return html


async def generate_certificate(
    name: str,
    course_name: str = "AUTONOMOUS VEHICLES",
    date_of_completion: str = None,
    output_filename: str = None
):
    """
    Generate a certificate using HTML/CSS rendered to image.
    
    Args:
        name: Name of the recipient
        course_name: Name of the course
        date_of_completion: Date of completion
        output_filename: Output filename
    """
    # Set defaults
    if date_of_completion is None:
        date_of_completion = datetime.now().strftime("%B %d, %Y")
    
    if output_filename is None:
        safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')
        output_filename = f"certificate_{safe_name}_html.png"
    
    # Create HTML content
    html_content = create_certificate_html(name, course_name, date_of_completion)
    
    # Generate certificate using Playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(
            viewport={'width': 1754, 'height': 2480},
            device_scale_factor=2  # For higher quality
        )
        
        # Set content and wait for fonts to load
        await page.set_content(html_content)
        await page.wait_for_load_state('networkidle')
        await asyncio.sleep(1)  # Extra time for fonts to render
        
        # Take screenshot
        output_path = Path(__file__).parent / output_filename
        await page.screenshot(
            path=str(output_path),
            full_page=True,
            type='png'
        )
        
        await browser.close()
    
    print(f"✓ Certificate generated successfully: {output_path}")
    return str(output_path)


def main():
    """Main function for command-line usage."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python generate_certificate_html.py <name> [course_name] [date]")
        print("\nExample:")
        print("  python generate_certificate_html.py 'John Doe'")
        print("  python generate_certificate_html.py 'Jane Smith' 'MACHINE LEARNING' 'October 18, 2025'")
        sys.exit(1)
    
    name = sys.argv[1]
    course_name = sys.argv[2] if len(sys.argv) > 2 else "AUTONOMOUS VEHICLES"
    date = sys.argv[3] if len(sys.argv) > 3 else None
    
    # Run async function
    asyncio.run(generate_certificate(name, course_name, date))


if __name__ == "__main__":
    main()

