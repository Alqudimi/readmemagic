from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
import requests
import base64
import json

github_bp = Blueprint('github', __name__)

@github_bp.route('/repo-info', methods=['POST'])
@cross_origin()
def get_repo_info():
    """الحصول على معلومات المستودع من GitHub"""
    try:
        data = request.get_json()
        github_url = data.get('github_url', '')
        access_token = data.get('access_token', '')  # اختياري
        
        if not github_url:
            return jsonify({
                'success': False,
                'error': 'GitHub URL is required'
            }), 400
        
        # استخراج معلومات المستودع من الرابط
        # مثال: https://github.com/username/repo-name
        try:
            parts = github_url.replace('https://github.com/', '').split('/')
            if len(parts) < 2:
                raise ValueError("Invalid GitHub URL format")
            
            owner = parts[0]
            repo = parts[1]
        except:
            return jsonify({
                'success': False,
                'error': 'Invalid GitHub URL format'
            }), 400
        
        # إعداد headers للطلب
        headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'ReadmeMagic-App'
        }
        
        if access_token:
            headers['Authorization'] = f'token {access_token}'
        
        # الحصول على معلومات المستودع
        repo_url = f'https://api.github.com/repos/{owner}/{repo}'
        response = requests.get(repo_url, headers=headers)
        
        if response.status_code == 404:
            return jsonify({
                'success': False,
                'error': 'Repository not found or private'
            }), 404
        elif response.status_code != 200:
            return jsonify({
                'success': False,
                'error': f'GitHub API error: {response.status_code}'
            }), response.status_code
        
        repo_data = response.json()
        
        # الحصول على معلومات المساهمين
        contributors_url = f'https://api.github.com/repos/{owner}/{repo}/contributors'
        contributors_response = requests.get(contributors_url, headers=headers)
        contributors = []
        
        if contributors_response.status_code == 200:
            contributors_data = contributors_response.json()
            contributors = [contributor['login'] for contributor in contributors_data[:10]]  # أول 10 مساهمين
        
        # الحصول على اللغات المستخدمة
        languages_url = f'https://api.github.com/repos/{owner}/{repo}/languages'
        languages_response = requests.get(languages_url, headers=headers)
        languages = []
        
        if languages_response.status_code == 200:
            languages_data = languages_response.json()
            languages = list(languages_data.keys())
        
        # إعداد البيانات المستخرجة
        extracted_info = {
            'name': repo_data.get('name', ''),
            'description': repo_data.get('description', ''),
            'license': repo_data.get('license', {}).get('name', '') if repo_data.get('license') else '',
            'contributors': contributors,
            'languages': languages,
            'stars': repo_data.get('stargazers_count', 0),
            'forks': repo_data.get('forks_count', 0),
            'issues': repo_data.get('open_issues_count', 0),
            'homepage': repo_data.get('homepage', ''),
            'topics': repo_data.get('topics', []),
            'created_at': repo_data.get('created_at', ''),
            'updated_at': repo_data.get('updated_at', '')
        }
        
        return jsonify({
            'success': True,
            'repo_info': extracted_info
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@github_bp.route('/update-readme', methods=['POST'])
@cross_origin()
def update_readme():
    """تحديث ملف README في المستودع"""
    try:
        data = request.get_json()
        github_url = data.get('github_url', '')
        access_token = data.get('access_token', '')
        readme_content = data.get('readme_content', '')
        commit_message = data.get('commit_message', 'Update README.md via ReadmeMagic')
        
        if not all([github_url, access_token, readme_content]):
            return jsonify({
                'success': False,
                'error': 'GitHub URL, access token, and README content are required'
            }), 400
        
        # استخراج معلومات المستودع
        try:
            parts = github_url.replace('https://github.com/', '').split('/')
            owner = parts[0]
            repo = parts[1]
        except:
            return jsonify({
                'success': False,
                'error': 'Invalid GitHub URL format'
            }), 400
        
        headers = {
            'Authorization': f'token {access_token}',
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'ReadmeMagic-App'
        }
        
        # الحصول على ملف README الحالي (إذا كان موجوداً)
        readme_url = f'https://api.github.com/repos/{owner}/{repo}/contents/README.md'
        get_response = requests.get(readme_url, headers=headers)
        
        sha = None
        if get_response.status_code == 200:
            current_readme = get_response.json()
            sha = current_readme['sha']
        
        # ترميز المحتوى الجديد
        encoded_content = base64.b64encode(readme_content.encode('utf-8')).decode('utf-8')
        
        # إعداد بيانات التحديث
        update_data = {
            'message': commit_message,
            'content': encoded_content,
            'branch': 'main'  # يمكن تخصيصه
        }
        
        if sha:
            update_data['sha'] = sha
        
        # تحديث الملف
        put_response = requests.put(readme_url, headers=headers, json=update_data)
        
        if put_response.status_code in [200, 201]:
            return jsonify({
                'success': True,
                'message': 'README.md updated successfully',
                'commit_url': put_response.json().get('commit', {}).get('html_url', '')
            })
        else:
            return jsonify({
                'success': False,
                'error': f'Failed to update README: {put_response.status_code}',
                'details': put_response.json()
            }), put_response.status_code
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@github_bp.route('/validate-token', methods=['POST'])
@cross_origin()
def validate_token():
    """التحقق من صحة رمز الوصول لـ GitHub"""
    try:
        data = request.get_json()
        access_token = data.get('access_token', '')
        
        if not access_token:
            return jsonify({
                'success': False,
                'error': 'Access token is required'
            }), 400
        
        headers = {
            'Authorization': f'token {access_token}',
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'ReadmeMagic-App'
        }
        
        # التحقق من الرمز عبر الحصول على معلومات المستخدم
        response = requests.get('https://api.github.com/user', headers=headers)
        
        if response.status_code == 200:
            user_data = response.json()
            return jsonify({
                'success': True,
                'valid': True,
                'user': {
                    'login': user_data.get('login', ''),
                    'name': user_data.get('name', ''),
                    'email': user_data.get('email', ''),
                    'avatar_url': user_data.get('avatar_url', '')
                }
            })
        else:
            return jsonify({
                'success': True,
                'valid': False,
                'error': 'Invalid access token'
            })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

