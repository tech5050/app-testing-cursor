"""
Export Service
Handles exporting presentations to different formats (PPTX, PDF, HTML)
"""

import os
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import weasyprint
from jinja2 import Template

def export_to_pptx(presentation_data, output_path):
    """Export presentation to PowerPoint format"""
    try:
        # Create a presentation object
        prs = Presentation()
        
        # Set slide size to widescreen (16:9)
        prs.slide_width = Inches(13.333)
        prs.slide_height = Inches(7.5)
        
        # Title slide layout
        title_slide_layout = prs.slide_layouts[0]
        
        # Add title slide
        title_slide = prs.slides.add_slide(title_slide_layout)
        title = title_slide.shapes.title
        subtitle = title_slide.placeholders[1]
        
        title.text = presentation_data.get('title', 'AI Generated Presentation')
        subtitle.text = f"Generated on {presentation_data.get('generated_at', 'Unknown date')}"
        
        # Content slide layout
        content_layout = prs.slide_layouts[1]  # Title and Content layout
        
        # Add content slides
        for slide_data in presentation_data.get('slides', []):
            slide = prs.slides.add_slide(content_layout)
            
            # Set title
            title_shape = slide.shapes.title
            title_shape.text = slide_data.get('title', 'Slide Title')
            
            # Add content
            content_placeholder = slide.placeholders[1]
            tf = content_placeholder.text_frame
            tf.clear()
            
            # Add content points
            content_list = slide_data.get('content', [])
            for i, point in enumerate(content_list):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.text = f"• {point}"
                p.level = 0
                
                # Style the text
                for run in p.runs:
                    run.font.size = Pt(18)
                    run.font.name = 'Calibri'
            
            # Add image concept as a note (since we don't have actual images)
            image_concept = slide_data.get('image_concept', '')
            if image_concept:
                # Add a text box for image concept
                left = Inches(8)
                top = Inches(2)
                width = Inches(4)
                height = Inches(1)
                
                textbox = slide.shapes.add_textbox(left, top, width, height)
                text_frame = textbox.text_frame
                text_frame.text = f"[Image: {image_concept}]"
                
                # Style the textbox
                for paragraph in text_frame.paragraphs:
                    for run in paragraph.runs:
                        run.font.size = Pt(12)
                        run.font.italic = True
                        run.font.color.rgb = RGBColor(128, 128, 128)
        
        # Save the presentation
        prs.save(output_path)
        return True
        
    except Exception as e:
        print(f"Error exporting to PPTX: {e}")
        raise

def export_to_pdf(presentation_data, output_path):
    """Export presentation to PDF format"""
    try:
        # First create HTML, then convert to PDF
        html_content = _generate_html_content(presentation_data)
        
        # Convert HTML to PDF using weasyprint
        weasyprint.HTML(string=html_content).write_pdf(output_path)
        return True
        
    except Exception as e:
        print(f"Error exporting to PDF: {e}")
        raise

def export_to_html(presentation_data, output_path):
    """Export presentation to HTML format"""
    try:
        html_content = _generate_html_content(presentation_data)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return True
        
    except Exception as e:
        print(f"Error exporting to HTML: {e}")
        raise

def _generate_html_content(presentation_data):
    """Generate HTML content for the presentation"""
    html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ presentation.title }}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        .presentation-container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .title-slide {
            background: white;
            border-radius: 15px;
            padding: 60px 40px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .title-slide h1 {
            font-size: 3rem;
            margin-bottom: 20px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .title-slide .subtitle {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 10px;
        }
        
        .slide {
            background: white;
            border-radius: 15px;
            padding: 40px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            page-break-inside: avoid;
        }
        
        .slide h2 {
            font-size: 2.5rem;
            margin-bottom: 30px;
            color: #2c3e50;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        
        .slide-content {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 30px;
            align-items: start;
        }
        
        .content-points {
            font-size: 1.2rem;
        }
        
        .content-points li {
            margin-bottom: 15px;
            list-style: none;
            position: relative;
            padding-left: 30px;
        }
        
        .content-points li:before {
            content: "▶";
            color: #667eea;
            font-weight: bold;
            position: absolute;
            left: 0;
        }
        
        .image-concept {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            border-left: 4px solid #667eea;
        }
        
        .image-concept h4 {
            color: #667eea;
            margin-bottom: 10px;
            font-size: 1rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .image-concept p {
            color: #666;
            font-style: italic;
            font-size: 0.9rem;
        }
        
        .slide-meta {
            margin-top: 20px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            font-size: 0.8rem;
            color: #999;
            text-align: right;
        }
        
        @media print {
            body {
                background: white;
            }
            
            .slide {
                page-break-inside: avoid;
                page-break-after: always;
                box-shadow: none;
                border: 1px solid #ddd;
            }
        }
        
        @media (max-width: 768px) {
            .slide-content {
                grid-template-columns: 1fr;
            }
            
            .title-slide h1 {
                font-size: 2rem;
            }
            
            .slide h2 {
                font-size: 1.8rem;
            }
        }
    </style>
</head>
<body>
    <div class="presentation-container">
        <!-- Title Slide -->
        <div class="title-slide">
            <h1>{{ presentation.title }}</h1>
            <p class="subtitle">{{ presentation.topic }}</p>
            <p class="subtitle">Generated: {{ presentation.generated_at }}</p>
            <p class="subtitle">Model: {{ presentation.model_used }} | Total Slides: {{ presentation.total_slides }}</p>
        </div>
        
        <!-- Content Slides -->
        {% for slide in presentation.slides %}
        <div class="slide">
            <h2>{{ slide.title }}</h2>
            <div class="slide-content">
                <div class="content-area">
                    <ul class="content-points">
                        {% for point in slide.content %}
                        <li>{{ point }}</li>
                        {% endfor %}
                    </ul>
                </div>
                <div class="image-concept">
                    <h4>Visual Concept</h4>
                    <p>{{ slide.image_concept }}</p>
                </div>
            </div>
            <div class="slide-meta">
                Slide {{ slide.id }} | Type: {{ slide.type }} | Generated by: {{ slide.generated_by }}
            </div>
        </div>
        {% endfor %}
    </div>
</body>
</html>
    """
    
    template = Template(html_template)
    return template.render(presentation=presentation_data)