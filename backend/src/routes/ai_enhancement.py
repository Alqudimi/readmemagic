from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
import openai
import os
import json

ai_bp = Blueprint('ai', __name__)

# إعداد OpenAI API
openai.api_key = os.getenv('OPENAI_API_KEY')

@ai_bp.route('/enhance-description', methods=['POST'])
@cross_origin()
def enhance_description():
    """تحسين وصف المشروع باستخدام OpenAI"""
    try:
        data = request.get_json()
        project_name = data.get('project_name', '')
        current_description = data.get('description', '')
        project_type = data.get('project_type', 'general')
        technologies = data.get('technologies', [])
        
        if not project_name:
            return jsonify({
                'success': False,
                'error': 'Project name is required'
            }), 400
        
        # إعداد prompt للذكاء الاصطناعي
        tech_list = ', '.join(technologies) if technologies else 'various technologies'
        
        prompt = f"""
        You are a professional technical writer specializing in creating compelling project descriptions for README files.
        
        Project Name: {project_name}
        Project Type: {project_type}
        Technologies Used: {tech_list}
        Current Description: {current_description if current_description else 'No description provided'}
        
        Please create a professional, engaging, and informative description for this project that:
        1. Clearly explains what the project does
        2. Highlights its key benefits and value proposition
        3. Mentions the target audience
        4. Is concise but comprehensive (2-3 sentences)
        5. Uses professional technical language
        
        Return only the enhanced description without any additional formatting or explanations.
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional technical writer who creates excellent project descriptions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.7
            )
            
            enhanced_description = response.choices[0].message.content.strip()
            
            return jsonify({
                'success': True,
                'enhanced_description': enhanced_description,
                'original_description': current_description
            })
            
        except Exception as openai_error:
            # في حالة فشل OpenAI، استخدم تحسين بسيط
            fallback_description = f"{project_name} is a {project_type} project built with {tech_list}. It provides powerful features and functionality to help users achieve their goals efficiently and effectively."
            
            return jsonify({
                'success': True,
                'enhanced_description': fallback_description,
                'original_description': current_description,
                'note': 'Used fallback enhancement due to AI service unavailability'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@ai_bp.route('/generate-features', methods=['POST'])
@cross_origin()
def generate_features():
    """توليد قائمة بالميزات المقترحة للمشروع"""
    try:
        data = request.get_json()
        project_name = data.get('project_name', '')
        description = data.get('description', '')
        project_type = data.get('project_type', 'general')
        technologies = data.get('technologies', [])
        
        if not project_name:
            return jsonify({
                'success': False,
                'error': 'Project name is required'
            }), 400
        
        tech_list = ', '.join(technologies) if technologies else 'various technologies'
        
        prompt = f"""
        Based on the following project information, suggest 5-8 key features that this project likely has:
        
        Project Name: {project_name}
        Description: {description}
        Project Type: {project_type}
        Technologies: {tech_list}
        
        Please provide a list of features that are:
        1. Realistic and relevant to the project type
        2. Technically sound based on the technologies used
        3. User-focused and benefit-oriented
        4. Concise (each feature in 3-8 words)
        
        Return the features as a JSON array of strings, nothing else.
        Example format: ["Feature 1", "Feature 2", "Feature 3"]
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a product manager who identifies key features for software projects. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.6
            )
            
            features_text = response.choices[0].message.content.strip()
            
            # محاولة تحليل JSON
            try:
                features = json.loads(features_text)
                if isinstance(features, list):
                    return jsonify({
                        'success': True,
                        'features': features
                    })
                else:
                    raise ValueError("Response is not a list")
            except:
                # في حالة فشل تحليل JSON، استخدم regex لاستخراج الميزات
                import re
                features = re.findall(r'"([^"]+)"', features_text)
                if features:
                    return jsonify({
                        'success': True,
                        'features': features[:8]  # أقصى 8 ميزات
                    })
                else:
                    raise ValueError("Could not parse features from response")
                    
        except Exception as openai_error:
            # ميزات افتراضية بناءً على نوع المشروع
            fallback_features = {
                'webapp': [
                    "User-friendly interface",
                    "Responsive design",
                    "Real-time updates",
                    "Secure authentication",
                    "Cross-platform compatibility"
                ],
                'library': [
                    "Easy integration",
                    "Comprehensive documentation",
                    "Lightweight and fast",
                    "TypeScript support",
                    "Extensive test coverage"
                ],
                'opensource': [
                    "Open source and free",
                    "Community-driven development",
                    "Regular updates",
                    "Comprehensive documentation",
                    "Easy contribution process"
                ]
            }
            
            features = fallback_features.get(project_type, [
                "Powerful functionality",
                "Easy to use",
                "Well documented",
                "Actively maintained",
                "Cross-platform support"
            ])
            
            return jsonify({
                'success': True,
                'features': features,
                'note': 'Used fallback features due to AI service unavailability'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@ai_bp.route('/improve-installation', methods=['POST'])
@cross_origin()
def improve_installation():
    """تحسين تعليمات التثبيت"""
    try:
        data = request.get_json()
        project_name = data.get('project_name', '')
        current_installation = data.get('installation', '')
        technologies = data.get('technologies', [])
        project_type = data.get('project_type', 'general')
        
        tech_list = ', '.join(technologies) if technologies else 'various technologies'
        
        prompt = f"""
        Improve the installation instructions for this project:
        
        Project Name: {project_name}
        Project Type: {project_type}
        Technologies: {tech_list}
        Current Instructions: {current_installation if current_installation else 'No instructions provided'}
        
        Please provide clear, step-by-step installation instructions that:
        1. Include prerequisites if needed
        2. Show the actual commands to run
        3. Are appropriate for the technologies used
        4. Include verification steps
        5. Are formatted for a README.md file
        
        Return only the improved installation instructions in markdown format.
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a technical documentation expert who writes clear installation instructions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=400,
                temperature=0.5
            )
            
            improved_installation = response.choices[0].message.content.strip()
            
            return jsonify({
                'success': True,
                'improved_installation': improved_installation,
                'original_installation': current_installation
            })
            
        except Exception as openai_error:
            # تعليمات افتراضية بناءً على التقنيات
            fallback_instructions = generate_fallback_installation(project_name, technologies, project_type)
            
            return jsonify({
                'success': True,
                'improved_installation': fallback_instructions,
                'original_installation': current_installation,
                'note': 'Used fallback instructions due to AI service unavailability'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@ai_bp.route('/improve-usage', methods=['POST'])
@cross_origin()
def improve_usage():
    """تحسين تعليمات الاستخدام"""
    try:
        data = request.get_json()
        project_name = data.get('project_name', '')
        current_usage = data.get('usage', '')
        technologies = data.get('technologies', [])
        project_type = data.get('project_type', 'general')
        features = data.get('features', [])
        
        tech_list = ', '.join(technologies) if technologies else 'various technologies'
        features_list = ', '.join(features) if features else 'various features'
        
        prompt = f"""
        Create comprehensive usage instructions for this project:
        
        Project Name: {project_name}
        Project Type: {project_type}
        Technologies: {tech_list}
        Key Features: {features_list}
        Current Usage: {current_usage if current_usage else 'No usage instructions provided'}
        
        Please provide clear usage instructions that:
        1. Show basic usage examples with code
        2. Demonstrate key features
        3. Include practical examples
        4. Are appropriate for the project type and technologies
        5. Are formatted for a README.md file with proper code blocks
        
        Return only the improved usage instructions in markdown format.
        """
        
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a technical documentation expert who writes clear usage examples with code."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.5
            )
            
            improved_usage = response.choices[0].message.content.strip()
            
            return jsonify({
                'success': True,
                'improved_usage': improved_usage,
                'original_usage': current_usage
            })
            
        except Exception as openai_error:
            # تعليمات افتراضية
            fallback_usage = generate_fallback_usage(project_name, technologies, project_type)
            
            return jsonify({
                'success': True,
                'improved_usage': fallback_usage,
                'original_usage': current_usage,
                'note': 'Used fallback usage instructions due to AI service unavailability'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def generate_fallback_installation(project_name, technologies, project_type):
    """توليد تعليمات تثبيت افتراضية"""
    if 'npm' in technologies or 'node' in technologies or 'javascript' in technologies:
        return f"""## Installation

```bash
# Clone the repository
git clone https://github.com/username/{project_name.lower().replace(' ', '-')}.git

# Navigate to project directory
cd {project_name.lower().replace(' ', '-')}

# Install dependencies
npm install

# Start the application
npm start
```"""
    elif 'python' in technologies or 'flask' in technologies or 'django' in technologies:
        return f"""## Installation

```bash
# Clone the repository
git clone https://github.com/username/{project_name.lower().replace(' ', '-')}.git

# Navigate to project directory
cd {project_name.lower().replace(' ', '-')}

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```"""
    else:
        return f"""## Installation

```bash
# Clone the repository
git clone https://github.com/username/{project_name.lower().replace(' ', '-')}.git

# Navigate to project directory
cd {project_name.lower().replace(' ', '-')}

# Follow the setup instructions in the documentation
```"""

def generate_fallback_usage(project_name, technologies, project_type):
    """توليد تعليمات استخدام افتراضية"""
    if project_type == 'library':
        return f"""## Usage

```javascript
// Import the library
import {project_name.replace(' ', '')} from '{project_name.lower().replace(' ', '-')}';

// Basic usage
const result = {project_name.replace(' ', '')}.method();
console.log(result);
```"""
    elif project_type == 'webapp':
        return f"""## Usage

1. Start the application following the installation instructions
2. Open your browser and navigate to `http://localhost:3000`
3. Use the interface to interact with the application
4. Refer to the documentation for advanced features"""
    else:
        return f"""## Usage

Basic usage example:

```bash
# Run the application
./{project_name.lower().replace(' ', '-')}

# Or follow the specific instructions for your use case
```

For more detailed usage instructions, please refer to the documentation."""

