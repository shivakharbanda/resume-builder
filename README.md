# Resume Builder

A Python-based resume generation system that creates professional, ATS-optimized HTML resumes from structured JSON data. The system uses Jinja2 templating to transform resume data into beautifully formatted HTML documents that are optimized for both screen viewing and PDF conversion.

## Features

- 📄 **Professional HTML Resume Generation**: Creates clean, modern resumes optimized for ATS parsing
- 🎨 **Dual-Optimized Styling**: CSS styles optimized for both screen viewing and print/PDF output
- 📋 **JSON Schema Validation**: Structured data format ensures consistency and completeness
- 🤖 **AI-Powered Content Generation**: Includes detailed prompts for generating resume content with LLMs
- 🔧 **Highly Customizable**: Easy to modify templates and styling for different resume formats
- 📱 **Responsive Design**: Looks great on all devices and prints perfectly

## Quick Start

### Prerequisites

- Python 3.6+
- pip

### Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   cd builder
   pip install -r requirements.txt
   ```

### Generate Your First Resume

1. **Option 1: Use the sample data**
   ```bash
   python resume_generator.py
   ```
   This will generate `generated_resume.html` using the provided `sample-resume.json`.

2. **Option 2: Create your own resume data**
   - Edit `sample-resume.json` with your information
   - Run the generator:
     ```bash
     python resume_generator.py
     ```

3. **Option 3: Generate JSON with AI**
   - Copy the content from `resume_prompt.txt`
   - Paste it into ChatGPT, Claude, or any other LLM
   - Provide your resume details to the AI
   - Save the generated JSON as your resume file
   - Update the file path in `resume_generator.py` if needed

## File Structure

```
builder/
├── resume_generator.py      # Main Python script
├── resume_template.html     # Jinja2 HTML template
├── resume_schema.json       # JSON schema for data validation
├── sample-resume.json       # Example resume data
├── resume_prompt.txt        # AI prompt for content generation
├── requirements.txt         # Python dependencies
└── generated_resume.html    # Output file (created after running)
```

## Understanding the JSON Structure

The resume data follows a specific JSON schema that includes these main sections:

### Required Fields
- **name**: Your full name
- **contact**: Contact information including location, email, phone, and social profiles
- **summary**: Professional summary (2-3 sentences)
- **experience**: Work experience with projects and achievements
- **skills**: Technical skills organized by category
- **projects**: Personal/side projects with links and descriptions
- **education**: Educational background

### Example JSON Structure
```json
{
  "name": "Your Name",
  "contact": {
    "location": "City, State",
    "email": "your.email@example.com",
    "phone": "555-123-4567",
    "profiles": [
      {
        "network": "LinkedIn",
        "url": "https://linkedin.com/in/yourprofile"
      }
    ]
  },
  "summary": "Your professional summary...",
  "experience": [
    {
      "title": "Job Title",
      "company": "Company Name",
      "startDate": "2020-01",
      "endDate": "2023-12",
      "projects": [
        {
          "name": "Project Name",
          "highlights": [
            "Achievement 1 with metrics",
            "Achievement 2 with impact"
          ]
        }
      ]
    }
  ],
  "skills": {
    "languages": ["Python", "JavaScript"],
    "frameworksAndLibraries": ["React", "Django"],
    "dataAndInfrastructure": ["PostgreSQL", "AWS"],
    "toolsAndPlatforms": ["Git", "Docker"]
  },
  "projects": [...],
  "education": [...]
}
```

## HTML Template Overview

The `resume_template.html` file is a Jinja2 template that includes:

### Key Features
- **Responsive CSS Grid Layout**: Professional two-column skills section
- **Print Optimization**: Special CSS media queries for perfect PDF generation
- **ATS-Friendly Markup**: Clean semantic HTML that parses well in applicant tracking systems
- **Typography**: Carefully chosen fonts and spacing for readability
- **Color Scheme**: Professional blue color palette with subtle accents

### Template Sections
1. **Header**: Name and contact information with social links
2. **Summary**: Professional overview
3. **Experience**: Work history with project-based achievements
4. **Skills**: Categorized technical skills in grid format
5. **Projects**: Personal projects with links
6. **Education**: Educational background
7. **Optional Sections**: Certifications, achievements (when data is provided)

## Customization Guide

### Modifying the Template

1. **Change Colors**: Update CSS variables in the `:root` section
   ```css
   :root {
     --brand: #2c3e50;        /* Primary color */
     --brand-soft: #34495e;   /* Secondary color */
     --ink: #333;             /* Text color */
   }
   ```

2. **Adjust Typography**: Modify font sizes and spacing variables
   ```css
   --fs-name: 16.4pt;      /* Name font size */
   --fs-section: 9.2pt;    /* Section headers */
   --sp-m: 7pt;            /* Spacing medium */
   ```

3. **Layout Changes**: Modify the HTML structure and CSS grid properties

### Creating New Templates

1. Copy `resume_template.html` to a new file
2. Modify the design, layout, and styling as needed
3. Update `resume_generator.py` to use your new template:
   ```python
   template_path = r"your_custom_template.html"
   ```

### Customizing the AI Prompt

1. Edit `resume_prompt.txt` to change the tone, style, or format requirements
2. Add specific instructions for your industry or role type
3. Modify the JSON schema section if you want different data fields

## Usage Examples

### Basic Generation
```bash
python resume_generator.py
```

### With Custom Files
```python
# Modify resume_generator.py
json_path = r"my-resume.json"
template_path = r"my-template.html" 
output_path = r"my-resume.html"
```

### Batch Generation
Create multiple resume versions by:
1. Preparing different JSON files for different roles
2. Using different templates for different industries
3. Running the generator for each combination

## AI-Powered Resume Generation

### Using the Prompt

1. **Copy the prompt**: Open `resume_prompt.txt` and copy the entire content
2. **Choose an LLM**: Use ChatGPT, Claude, Gemini, or any other language model
3. **Provide your information**: Paste the prompt and add your:
   - Work experience details
   - Skills and technologies
   - Education information
   - Project descriptions
   - Target role/industry

4. **Get structured output**: The AI will return properly formatted JSON
5. **Save and use**: Save the JSON response and use it with the generator

### Tips for Better AI Results
- Be specific about achievements and metrics
- Mention the target role or industry
- Include all relevant technologies and tools
- Provide context for your projects and their impact

## Output and Usage

### Generated Resume
- **File**: `generated_resume.html`
- **Viewing**: Open in any web browser
- **PDF Conversion**: Open the generated resume in your browser and press `Ctrl + P` (or `Cmd + P` on Mac), then choose "Save as PDF" to save the resume as a single-page, ready-to-share PDF
- **Printing**: Optimized for A4 and Letter size paper

### Sample Output
Check out `generated_resume.html` for an example of what the final resume looks like, or view a live sample at: **https://shivakharbanda.github.io/resume-builder/**

The sample demonstrates:
- Professional formatting and typography
- Project-based experience presentation
- Clean skills categorization
- Clickable social media and project links

## Troubleshooting

### Common Issues

1. **Template not found**: Ensure file paths are correct in `resume_generator.py`
2. **JSON format errors**: Validate your JSON against the schema in `resume_schema.json`
3. **Missing data sections**: The template gracefully handles missing optional sections
4. **Print formatting**: Use your browser's print preview to check PDF output

### Validation
The system includes error handling for:
- Missing JSON files
- Invalid JSON format
- Template loading errors
- File writing permissions

## Contributing

Feel free to:
- Create new resume templates
- Improve the CSS styling
- Add new sections to the JSON schema
- Enhance the AI prompts
- Submit bug fixes and improvements

## License

This project is open source and available for personal and commercial use.

---

**Need help?** Check the sample files, modify the templates, and experiment with different data structures to create the perfect resume for your needs!