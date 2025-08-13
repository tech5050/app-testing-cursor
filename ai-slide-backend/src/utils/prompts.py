"""
System Prompts for AI Slide Generation
Contains all the prompts used to guide AI models in generating presentation content
"""

def get_outline_generation_prompt(user_topic):
    """Generate prompt for creating presentation outline"""
    return f"""As an expert presentation designer and content strategist, your task is to create a detailed, logical, and engaging outline for a presentation on the following topic: "{user_topic}".

Your outline should include:
- A compelling main title for the presentation.
- A clear introduction slide (e.g., "Introduction", "Overview").
- 3-7 main sections, each representing a key aspect of the topic.
- For each main section, suggest 2-4 sub-points or specific content areas that should be covered on individual slides.
- A concise conclusion slide (e.g., "Summary", "Key Takeaways", "Q&A").

Ensure the outline flows logically and covers the topic comprehensively. The tone should be informative and professional.

Output the outline in a structured JSON format like this:
{{
  "title": "Main Presentation Title",
  "slides": [
    {{
      "type": "introduction",
      "title": "Introduction",
      "content": ["Brief overview of the topic", "Purpose of the presentation"]
    }},
    {{
      "type": "main",
      "title": "Main Section 1 Title",
      "content": ["Sub-point 1.1", "Sub-point 1.2", "Sub-point 1.3"]
    }},
    {{
      "type": "conclusion",
      "title": "Conclusion",
      "content": ["Summary of key points", "Call to action/Future outlook"]
    }}
  ]
}}"""

def get_slide_content_prompt(overall_topic, slide_title, slide_context=""):
    """Generate prompt for individual slide content"""
    context_part = f" Context from outline: {slide_context}" if slide_context else ""
    
    return f"""Based on the overall presentation topic: "{overall_topic}" and the specific slide title: "{slide_title}".{context_part}

Generate concise and impactful content for this single presentation slide.

Your content should:
- Be limited to 100-150 words, focusing on key information.
- Use bullet points or short paragraphs for readability.
- Highlight the most important aspects related to the slide title.
- Maintain a professional and informative tone consistent with the presentation.
- Suggest a relevant image or icon concept that visually represents the slide's content.

Output the content in JSON format:
{{
  "title": "{slide_title}",
  "content": [
    "Key point 1",
    "Key point 2", 
    "Supporting detail"
  ],
  "image_concept": "Description of image/icon that would enhance this slide"
}}"""

def get_slide_refinement_prompt(original_content, overall_topic, keywords=""):
    """Generate prompt for refining/elaborating slide content (online mode)"""
    keywords_part = f" Focus on these keywords: {keywords}" if keywords else ""
    
    return f"""Refine and elaborate on the following slide content, focusing on providing more in-depth information and potentially incorporating recent trends.{keywords_part}

Original slide content:
{original_content}

Overall presentation topic: "{overall_topic}"

Your refined content should:
- Be more detailed (up to 200 words).
- Maintain conciseness and readability (use bullet points where appropriate).
- Provide additional context or examples.
- Suggest an updated or alternative image/icon concept if applicable.

Output the refined content in JSON format:
{{
  "title": "Slide Title",
  "content": [
    "Enhanced key point 1 with more detail",
    "Enhanced key point 2 with examples",
    "Additional supporting information"
  ],
  "image_concept": "Updated or alternative image/icon description"
}}"""

def get_offline_content_prompt(slide_title):
    """Generate prompt for offline/fallback content generation"""
    return f"""Generate basic, generic content for a presentation slide with the title: "{slide_title}".

This is an offline generation request, so rely on general knowledge and common understanding of the topic.

Your content should:
- Be brief (50-80 words).
- Use simple language and structure.
- Provide a general overview related to the slide title.
- Suggest a generic image or icon concept.

Output the content in JSON format:
{{
  "title": "{slide_title}",
  "content": [
    "General point 1",
    "General point 2",
    "Basic supporting detail"
  ],
  "image_concept": "Simple, generic image description"
}}"""

# Offline templates for basic slide generation
OFFLINE_TEMPLATES = {
    "introduction": {
        "title": "Introduction",
        "content": [
            "Welcome to this presentation",
            "Overview of key topics we'll cover",
            "Goals and objectives for today"
        ],
        "image_concept": "Welcome or introduction icon"
    },
    "overview": {
        "title": "Overview",
        "content": [
            "Main topics and agenda",
            "Key areas of focus",
            "Expected outcomes"
        ],
        "image_concept": "Overview or roadmap diagram"
    },
    "main_points": {
        "title": "Main Points",
        "content": [
            "Primary concept or idea",
            "Supporting evidence or examples",
            "Practical applications"
        ],
        "image_concept": "Relevant topic illustration"
    },
    "conclusion": {
        "title": "Conclusion",
        "content": [
            "Summary of key takeaways",
            "Next steps or action items",
            "Thank you and questions"
        ],
        "image_concept": "Conclusion or summary icon"
    }
}

def get_offline_template(slide_type="main_points"):
    """Get a basic offline template for slide generation"""
    return OFFLINE_TEMPLATES.get(slide_type, OFFLINE_TEMPLATES["main_points"])