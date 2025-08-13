"""
Slides Routes
API endpoints for slide generation and management
"""

from flask import Blueprint, request, jsonify, send_file
import json
import io
import os
import tempfile
from datetime import datetime
import sys
import os
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, current_dir)

from utils.ai_service import ai_service
from utils.ai_config import get_available_models
from utils.export_service import export_to_pptx, export_to_pdf, export_to_html

slides_bp = Blueprint('slides', __name__)

@slides_bp.route('/generate', methods=['POST'])
def generate_slides():
    """Generate slides from user input"""
    try:
        data = request.get_json()
        
        # Extract parameters
        topic = data.get('topic', '').strip()
        model_name = data.get('model', 'gemini')
        online_mode = data.get('online_mode', True)
        
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        if model_name not in get_available_models():
            return jsonify({'error': f'Invalid model: {model_name}'}), 400
        
        # Generate presentation outline
        print(f"Generating slides for topic: {topic} using {model_name} (online: {online_mode})")
        
        outline = ai_service.generate_presentation_outline(
            topic=topic,
            model_name=model_name,
            online_mode=online_mode
        )
        
        # Generate detailed content for each slide
        slides = []
        for slide_info in outline.get('slides', []):
            slide_content = ai_service.generate_slide_content(
                overall_topic=topic,
                slide_title=slide_info['title'],
                model_name=model_name,
                online_mode=online_mode
            )
            
            # Merge outline info with generated content
            slide = {
                'id': len(slides) + 1,
                'type': slide_info.get('type', 'main'),
                'title': slide_content.get('title', slide_info['title']),
                'content': slide_content.get('content', slide_info.get('content', [])),
                'image_concept': slide_content.get('image_concept', 'Relevant illustration'),
                'generated_by': slide_content.get('generated_by', model_name)
            }
            slides.append(slide)
        
        response = {
            'success': True,
            'presentation': {
                'title': outline.get('title', f'Presentation: {topic}'),
                'topic': topic,
                'slides': slides,
                'generated_at': datetime.now().isoformat(),
                'model_used': model_name,
                'online_mode': online_mode,
                'total_slides': len(slides)
            }
        }
        
        return jsonify(response)
    
    except Exception as e:
        print(f"Error generating slides: {e}")
        return jsonify({'error': f'Failed to generate slides: {str(e)}'}), 500

@slides_bp.route('/models', methods=['GET'])
def get_available_ai_models():
    """Get list of available AI models"""
    try:
        models = get_available_models()
        model_info = []
        
        from utils.ai_config import AI_MODELS
        for model_key in models:
            model_config = AI_MODELS[model_key]
            model_info.append({
                'key': model_key,
                'name': model_config['name'],
                'type': model_config['type']
            })
        
        return jsonify({
            'success': True,
            'models': model_info
        })
    
    except Exception as e:
        return jsonify({'error': f'Failed to get models: {str(e)}'}), 500

@slides_bp.route('/export/<format>', methods=['POST'])
def export_presentation(format):
    """Export presentation to different formats"""
    try:
        data = request.get_json()
        presentation = data.get('presentation')
        
        if not presentation:
            return jsonify({'error': 'Presentation data is required'}), 400
        
        if format not in ['pptx', 'pdf', 'html']:
            return jsonify({'error': 'Invalid export format'}), 400
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=f'.{format}') as tmp_file:
            tmp_filename = tmp_file.name
        
        try:
            if format == 'pptx':
                export_to_pptx(presentation, tmp_filename)
                mimetype = 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
            elif format == 'pdf':
                export_to_pdf(presentation, tmp_filename)
                mimetype = 'application/pdf'
            elif format == 'html':
                export_to_html(presentation, tmp_filename)
                mimetype = 'text/html'
            
            # Send file
            filename = f"{presentation.get('title', 'presentation')}.{format}"
            
            def remove_file(response):
                try:
                    os.unlink(tmp_filename)
                except:
                    pass
                return response
            
            response = send_file(
                tmp_filename,
                mimetype=mimetype,
                as_attachment=True,
                download_name=filename
            )
            
            # Schedule file cleanup after response
            response.call_on_close(lambda: remove_file(response))
            
            return response
        
        except Exception as e:
            # Clean up temp file on error
            try:
                os.unlink(tmp_filename)
            except:
                pass
            raise e
    
    except Exception as e:
        print(f"Export error: {e}")
        return jsonify({'error': f'Failed to export presentation: {str(e)}'}), 500

@slides_bp.route('/refine', methods=['POST'])
def refine_slide():
    """Refine a specific slide with additional AI processing"""
    try:
        data = request.get_json()
        
        slide_content = data.get('slide_content')
        overall_topic = data.get('overall_topic', '')
        model_name = data.get('model', 'gemini')
        keywords = data.get('keywords', '')
        
        if not slide_content:
            return jsonify({'error': 'Slide content is required'}), 400
        
        # Use refinement prompt (this would be for online mode with more detailed content)
        refined_content = ai_service.generate_slide_content(
            overall_topic=overall_topic,
            slide_title=slide_content.get('title', ''),
            model_name=model_name,
            online_mode=True
        )
        
        return jsonify({
            'success': True,
            'refined_slide': refined_content
        })
    
    except Exception as e:
        return jsonify({'error': f'Failed to refine slide: {str(e)}'}), 500

@slides_bp.route('/health', methods=['GET'])
def health_check():
    """Health check for slides service"""
    return jsonify({
        'status': 'healthy',
        'service': 'slides',
        'available_models': get_available_models()
    })