#!/usr/bin/env python3
"""
Example script showing how to use the HTML-based certificate generator.
"""

import asyncio
from generate_certificate_html import generate_certificate


async def main():
    """Generate example certificates."""
    
    # Example 1: Generate certificate with just a name
    await generate_certificate("Rupesh Kumar")
    
    # Example 2: Generate certificate with custom course and date
    await generate_certificate(
        name="Priya Sharma",
        course_name="MACHINE LEARNING & AI",
        date_of_completion="October 18, 2025"
    )
    
    # Example 3: Generate multiple certificates
    students = [
        "Amit Patel",
        "Neha Gupta",
        "Rajesh Singh"
    ]
    
    for student in students:
        await generate_certificate(student)
    
    print("\n✓ All certificates generated successfully!")


if __name__ == "__main__":
    asyncio.run(main())

