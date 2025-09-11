from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
import json
import os

readme_bp = Blueprint('readme', __name__)

# قوالب README الافتراضية
DEFAULT_TEMPLATES = {
    'basic': {
        'id': 'basic',
        'name': 'Basic Project',
        'description': 'Simple template for basic projects',
        'content': '''# {{projectName}}

{{description}}

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Installation

{{installation}}

## Usage

{{usage}}

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the {{license}} License.

---

*Generated with ❤️ by [ReadmeMagic](https://readmemagic.com) - © 2024 Alqudimi Technology. All rights reserved.*'''
    },
    'library': {
        'id': 'library',
        'name': 'Library/Package',
        'description': 'Template for libraries and packages',
        'content': '''# {{projectName}}

{{description}}

## Installation

{{installation}}

## Usage

{{usage}}

## API Reference

### Main Functions

```javascript
// Example usage
import {{projectName}} from '{{projectName}}';

const result = {{projectName}}.method();
```

## Contributing

{{contributing}}

## License

This project is licensed under the {{license}} License.

---

*Generated with ❤️ by [ReadmeMagic](https://readmemagic.com) - © 2024 Alqudimi Technology. All rights reserved.*'''
    },
    'webapp': {
        'id': 'webapp',
        'name': 'Web Application',
        'description': 'Template for web applications',
        'content': '''# {{projectName}}

{{description}}

## Features

{{features}}

## Screenshots

![Screenshot](screenshot.png)

## Installation

{{installation}}

## Usage

{{usage}}

## Deployment

Instructions for deploying this application:

1. Build the project
2. Configure environment variables
3. Deploy to your preferred platform

## Contributing

{{contributing}}

## License

This project is licensed under the {{license}} License.

---

*Generated with ❤️ by [ReadmeMagic](https://readmemagic.com) - © 2024 Alqudimi Technology. All rights reserved.*'''
    },
    'opensource': {
        'id': 'opensource',
        'name': 'Open Source',
        'description': 'Template for open source projects',
        'content': '''# {{projectName}}

{{description}}

## Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### How to Contribute

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).

## License

This project is licensed under the {{license}} License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Thanks to all contributors
- Special thanks to the open source community

---

*Generated with ❤️ by [ReadmeMagic](https://readmemagic.com) - © 2024 Alqudimi Technology. All rights reserved.*'''
    }
}

@readme_bp.route('/templates', methods=['GET'])
@cross_origin()
def get_templates():
    """الحصول على جميع القوالب المتاحة"""
    try:
        templates = []
        for template_id, template_data in DEFAULT_TEMPLATES.items():
            templates.append({
                'id': template_data['id'],
                'name': template_data['name'],
                'description': template_data['description'],
                'preview': template_data['content'][:200] + '...'
            })
        
        return jsonify({
            'success': True,
            'templates': templates
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@readme_bp.route('/generate', methods=['POST'])
@cross_origin()
def generate_readme():
    """توليد ملف README بناءً على البيانات المرسلة"""
    try:
        data = request.get_json()
        
        # استخراج البيانات
        project_name = data.get('name', 'Project Name')
        description = data.get('description', 'Project description here...')
        license_type = data.get('license', 'MIT')
        installation = data.get('installation', 'Installation instructions here...')
        usage = data.get('usage', 'Usage instructions here...')
        features = data.get('features', [])
        contributors = data.get('contributors', [])
        github_url = data.get('githubUrl', '')
        website_url = data.get('websiteUrl', '')
        template_id = data.get('template', 'basic')
        
        # الحصول على القالب
        template = DEFAULT_TEMPLATES.get(template_id, DEFAULT_TEMPLATES['basic'])
        readme_content = template['content']
        
        # استبدال المتغيرات
        replacements = {
            '{{projectName}}': project_name,
            '{{description}}': description,
            '{{license}}': license_type,
            '{{installation}}': installation,
            '{{usage}}': usage,
            '{{contributing}}': 'Contributions are welcome! Please feel free to submit a Pull Request.',
        }
        
        # إضافة الميزات إذا كانت موجودة
        if features:
            features_text = '\n'.join([f'- {feature}' for feature in features])
            replacements['{{features}}'] = features_text
        else:
            replacements['{{features}}'] = '- Feature 1\n- Feature 2\n- Feature 3'
        
        # استبدال جميع المتغيرات
        for placeholder, value in replacements.items():
            readme_content = readme_content.replace(placeholder, value)
        
        # إضافة روابط إضافية إذا كانت موجودة
        if github_url:
            readme_content += f'\n\n## Repository\n\n[GitHub Repository]({github_url})'
        
        if website_url:
            readme_content += f'\n\n## Website\n\n[Visit Website]({website_url})'
        
        # إضافة المساهمين إذا كانوا موجودين
        if contributors:
            contributors_text = '\n'.join([f'- {contributor}' for contributor in contributors])
            readme_content += f'\n\n## Contributors\n\n{contributors_text}'
        
        return jsonify({
            'success': True,
            'readme': readme_content
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@readme_bp.route('/enhance', methods=['POST'])
@cross_origin()
def enhance_content():
    """تحسين المحتوى باستخدام الذكاء الاصطناعي (سيتم تنفيذه لاحقاً)"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        enhancement_type = data.get('type', 'general')  # general, description, features, etc.
        
        # هذا مؤقت - سيتم استبداله بـ OpenAI API لاحقاً
        enhanced_content = content
        
        if enhancement_type == 'description':
            enhanced_content = f"Enhanced: {content}"
        elif enhancement_type == 'features':
            enhanced_content = f"Improved features: {content}"
        
        return jsonify({
            'success': True,
            'enhanced_content': enhanced_content,
            'original_content': content
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

