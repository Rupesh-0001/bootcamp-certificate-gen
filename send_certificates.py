#!/usr/bin/env python3
"""
Certificate Generator and Email Sender
Reads names and emails from XLSX, generates certificates, and emails them.
"""

import asyncio
import base64
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
from datetime import datetime
from playwright.async_api import async_playwright
import pandas as pd


# ============== EMAIL CONFIGURATION ==============
# Update these with your credentials
EMAIL_CONFIG = {
    'email': 'no-reply@robolearn.in',  # Your email
    'password': 'RoboLearn@2412',  # Your email password
    'sender_name': 'Robolearn India',
    'smtp_server': 'smtp.hostinger.com',  # Update if different
}

# ============== CERTIFICATE CONFIGURATION ==============
COURSE_NAME = "AUTONOMOUS VEHICLES"
DATE_OF_COMPLETION = datetime.now().strftime("%B %d, %Y")  # Or set custom date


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


async def generate_certificate(name: str, course_name: str, date_of_completion: str, output_filename: str):
    """Generate a certificate using HTML/CSS rendered to image."""
    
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
    
    return str(output_path)


def send_email(recipient_email: str, recipient_name: str, attachment_path: str):
    """Send certificate via email with professional HTML content"""
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['From'] = f"{EMAIL_CONFIG['sender_name']} <{EMAIL_CONFIG['email']}>"
        msg['To'] = recipient_email
        msg['Subject'] = f"Certificate of Completion - Autonomous Vehicles Workshop | Robolearn India"
        msg['Bcc'] = "support@robolearn.in"
        
        # Professional HTML email content
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background-color: #2c3e50; color: white; padding: 20px; text-align: center; }}
        .content {{ padding: 20px; background-color: #f9f9f9; }}
        .footer {{ padding: 20px; text-align: center; font-size: 12px; color: #666; }}
        .button {{ background-color: #3498db; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; display: inline-block; margin: 10px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎓 Congratulations {recipient_name}!</h1>
        </div>
        <div class="content">
            <p>Dear {recipient_name},</p>
            
            <p>We are pleased to inform you that you have successfully completed the <strong>Autonomous Vehicles Workshop</strong> by Robolearn India!</p>
            
            <p>Your dedication and hard work throughout the course have been remarkable. Please find your certificate of completion attached to this email.</p>
            
            <p><strong>Course Highlights:</strong></p>
            <ul>
                <li>Deep Learning & Computer Vision</li>
                <li>Perception for Autonomous Systems</li>
                <li>Localization, Mapping, and Sensor Fusion</li>
                <li>Path Planning & Motion Control</li>
            </ul>
            
            <p>We hope this course has equipped you with valuable skills for your journey in autonomous vehicle technologies.</p>
            
            <p>Keep learning and building amazing things!</p>
            
            <p>Best regards,<br>
            <strong>Robolearn India Team</strong></p>
        </div>
        <div class="footer">
            <p>© 2025 Robolearn India LLP. All rights reserved.</p>
            <p>Visit us at <a href="https://robolearn.in">robolearn.in</a></p>
        </div>
    </div>
</body>
</html>
        """
        
        # Attach HTML content
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        # Attach certificate file
        with open(attachment_path, "rb") as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            
            filename = f"certificate_{recipient_name.replace(' ', '_')}.png"
            part.add_header('Content-Disposition', f'attachment; filename= {filename}')
            msg.attach(part)
        
        # Attach resource file if it exists
        resource_file_path = os.path.join("resources", "Autonomous_Industry_Guide.pdf")
        if os.path.exists(resource_file_path):
            try:
                with open(resource_file_path, "rb") as resource_file:
                    resource_part = MIMEBase('application', 'pdf')
                    resource_part.set_payload(resource_file.read())
                    encoders.encode_base64(resource_part)
                    
                    resource_part.add_header(
                        'Content-Disposition',
                        f'attachment; filename= Autonomous_Industry_Guide.pdf'
                    )
                    msg.attach(resource_part)
                print(f"  📎 Resource file attached: Autonomous_Industry_Guide.pdf")
            except Exception as resource_error:
                print(f"  ⚠️ Warning: Could not attach resource file: {resource_error}")
        
        # Try multiple SMTP configurations
        smtp_configs = [
            # Hostinger with SSL
            {
                'server': EMAIL_CONFIG['smtp_server'],
                'port': 465,
                'use_tls': False,
                'use_ssl': True
            },
            # Hostinger with TLS
            {
                'server': EMAIL_CONFIG['smtp_server'],
                'port': 587,
                'use_tls': True,
                'use_ssl': False
            },
            # Gmail fallback
            {
                'server': 'smtp.gmail.com',
                'port': 587,
                'use_tls': True,
                'use_ssl': False
            }
        ]
        
        for config in smtp_configs:
            try:
                print(f"  Trying {config['server']}:{config['port']} (TLS:{config['use_tls']}, SSL:{config['use_ssl']})")
                
                if config['use_ssl']:
                    server = smtplib.SMTP_SSL(config['server'], config['port'])
                else:
                    server = smtplib.SMTP(config['server'], config['port'])
                    server.ehlo()
                    
                    if config['use_tls']:
                        server.starttls()
                        server.ehlo()
                
                server.login(EMAIL_CONFIG['email'], EMAIL_CONFIG['password'])
                server.send_message(msg)
                server.quit()
                
                print(f"  ✅ Email sent successfully using {config['server']}:{config['port']}")
                return True
                
            except Exception as smtp_error:
                print(f"  ❌ Failed with {config['server']}:{config['port']} - {smtp_error}")
                try:
                    server.quit()
                except:
                    pass
                continue
        
        print(f"  ❌ All SMTP configurations failed for {recipient_email}")
        return False
        
    except Exception as e:
        print(f"Error preparing email for {recipient_email}: {e}")
        return False


async def process_single_certificate(name: str, email: str, course_name: str, date_of_completion: str):
    """Generate and send certificate for a single recipient."""
    print(f"\n{'='*60}")
    print(f"Processing: {name} ({email})")
    print(f"{'='*60}")
    
    try:
        # Generate certificate
        safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')
        output_filename = f"certificate_{safe_name}_temp.png"
        
        print(f"📄 Generating certificate...")
        cert_path = await generate_certificate(name, course_name, date_of_completion, output_filename)
        print(f"✓ Certificate generated: {cert_path}")
        
        # Send email
        print(f"📧 Sending email...")
        success = send_email(email, name, cert_path)
        
        # Clean up temporary certificate file
        try:
            os.remove(cert_path)
            print(f"🗑️ Temporary file cleaned up")
        except:
            pass
        
        if success:
            print(f"✅ SUCCESS: Certificate sent to {name}")
            return True
        else:
            print(f"❌ FAILED: Could not send certificate to {name}")
            return False
            
    except Exception as e:
        print(f"❌ ERROR processing {name}: {e}")
        return False


async def main():
    """Main function to process all certificates."""
    print("\n" + "="*60)
    print("Certificate Generator and Email Sender")
    print("="*60)
    
    # Check if base.jpeg exists
    base_image_path = Path(__file__).parent / "base.jpeg"
    if not base_image_path.exists():
        print("❌ Error: base.jpeg not found!")
        print("Please ensure base.jpeg is in the same directory as this script.")
        return
    
    # Find XLSX file in current directory
    xlsx_files = list(Path(__file__).parent.glob("*.xlsx"))
    
    if not xlsx_files:
        print("❌ Error: No XLSX file found in current directory!")
        print("\nPlease create an XLSX file with columns: 'Name' and 'Email'")
        print("Example:")
        print("  Name              | Email")
        print("  John Doe          | john@example.com")
        print("  Jane Smith        | jane@example.com")
        return
    
    # Use the first XLSX file found
    xlsx_file = xlsx_files[0]
    print(f"\n📊 Reading data from: {xlsx_file.name}")
    
    try:
        # Read XLSX file
        df = pd.read_excel(xlsx_file)
        
        # Check if required columns exist
        if 'Name' not in df.columns or 'Email' not in df.columns:
            print("❌ Error: XLSX file must have 'Name' and 'Email' columns!")
            print(f"Found columns: {', '.join(df.columns)}")
            return
        
        # Remove rows with missing data
        df = df.dropna(subset=['Name', 'Email'])
        
        print(f"✓ Found {len(df)} recipients")
        
        # Confirm before sending
        print(f"\n⚠️ About to send {len(df)} certificates")
        print(f"Course: {COURSE_NAME}")
        print(f"Date: {DATE_OF_COMPLETION}")
        print(f"From: {EMAIL_CONFIG['email']}")
        
        response = input("\nDo you want to proceed? (yes/no): ").strip().lower()
        if response not in ['yes', 'y']:
            print("❌ Operation cancelled")
            return
        
        # Process each recipient
        results = []
        for idx, row in df.iterrows():
            name = str(row['Name']).strip()
            email = str(row['Email']).strip()
            
            success = await process_single_certificate(name, email, COURSE_NAME, DATE_OF_COMPLETION)
            results.append({
                'name': name,
                'email': email,
                'success': success
            })
            
            # Small delay between emails to avoid rate limiting
            if idx < len(df) - 1:
                await asyncio.sleep(2)
        
        # Print summary
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        
        successful = sum(1 for r in results if r['success'])
        failed = len(results) - successful
        
        print(f"✅ Successful: {successful}/{len(results)}")
        print(f"❌ Failed: {failed}/{len(results)}")
        
        if failed > 0:
            print("\nFailed recipients:")
            for r in results:
                if not r['success']:
                    print(f"  - {r['name']} ({r['email']})")
        
        print("\n✓ All done!")
        
    except Exception as e:
        print(f"❌ Error reading XLSX file: {e}")
        return


if __name__ == "__main__":
    asyncio.run(main())

