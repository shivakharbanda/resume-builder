#!/usr/bin/env python3
"""
Resume Generator Script
Reads JSON resume data and generates HTML using Jinja2 template
"""

import json
import os
from pathlib import Path
from jinja2 import Template

def load_resume_data(json_path):
    """Load resume data from JSON file"""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found at {json_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format - {e}")
        return None

def load_template(template_path):
    """Load Jinja2 template from file"""
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
        return Template(template_content)
    except FileNotFoundError:
        print(f"Error: Template file not found at {template_path}")
        return None

def generate_resume_html(resume_data, template):
    """Generate HTML from resume data and template"""
    try:
        return template.render(**resume_data)
    except Exception as e:
        print(f"Error rendering template: {e}")
        return None

def save_html_output(html_content, output_path):
    """Save generated HTML to file"""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"✅ Resume generated successfully: {output_path}")
        return True
    except Exception as e:
        print(f"Error saving HTML file: {e}")
        return False

def main():
    # File paths
    json_path = r"sample-resume.json"
    template_path = r"resume_template.html"
    output_path = r"generated_resume.html"
    
    print("🚀 Starting resume generation...")
    
    # Load resume data
    print(f"📄 Loading resume data from: {json_path}")
    resume_data = load_resume_data(json_path)
    if not resume_data:
        return
    
    # Load template
    print(f"📋 Loading template from: {template_path}")
    template = load_template(template_path)
    if not template:
        return
    
    # Generate HTML
    print("⚙️  Generating HTML...")
    html_content = generate_resume_html(resume_data, template)
    if not html_content:
        return
    
    # Save output
    print(f"💾 Saving to: {output_path}")
    save_html_output(html_content, output_path)

if __name__ == "__main__":
    main()