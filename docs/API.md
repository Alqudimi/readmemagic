# ReadmeMagic API Documentation

## Overview

The ReadmeMagic API provides programmatic access to all the features available in the web interface. This RESTful API allows you to generate README files, manage templates, enhance content with AI, and integrate with GitHub repositories.

## Base URL

```
http://localhost:5002/api
```

For production deployments, replace `localhost:5002` with your actual domain.

## Authentication

Most endpoints are publicly accessible. GitHub integration endpoints require a valid GitHub access token.

### GitHub Token Authentication

```http
Authorization: Bearer YOUR_GITHUB_TOKEN
```

Or include the token in the request body:

```json
{
  "access_token": "YOUR_GITHUB_TOKEN"
}
```

## Response Format

All API responses follow a consistent format:

### Success Response
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully"
}
```

### Error Response
```json
{
  "success": false,
  "error": "Error description",
  "code": "ERROR_CODE"
}
```

## Endpoints

### README Generation

#### Generate README
Generate a README.md file based on project information and selected template.

```http
POST /readme/generate
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "Project Name",
  "description": "Detailed project description",
  "license": "MIT",
  "template": "basic",
  "installation": "npm install my-project",
  "usage": "import MyProject from 'my-project'",
  "features": ["Feature 1", "Feature 2", "Feature 3"],
  "contributors": ["John Doe", "Jane Smith"],
  "githubUrl": "https://github.com/user/repo",
  "websiteUrl": "https://myproject.com"
}
```

**Response:**
```json
{
  "success": true,
  "readme": "# Project Name\n\nDetailed project description...",
  "template_used": "basic"
}
```

### Template Management

#### Get All Templates
Retrieve all available README templates.

```http
GET /readme/templates
```

**Response:**
```json
{
  "success": true,
  "templates": [
    {
      "id": "basic",
      "name": "Basic Project",
      "description": "Simple template for basic projects",
      "preview": "# {{projectName}}\n\n{{description}}..."
    },
    {
      "id": "library",
      "name": "Library/Package",
      "description": "Template for libraries and packages",
      "preview": "# {{projectName}}\n\n{{description}}..."
    }
  ]
}
```

### AI Enhancement

#### Enhance Description
Improve project description using AI.

```http
POST /ai/enhance-description
Content-Type: application/json
```

**Request Body:**
```json
{
  "project_name": "My Awesome Project",
  "description": "A simple web app",
  "project_type": "webapp",
  "technologies": ["React", "Node.js", "MongoDB"]
}
```

**Response:**
```json
{
  "success": true,
  "enhanced_description": "My Awesome Project is a modern web application built with React, Node.js, and MongoDB. It provides powerful features and functionality to help users achieve their goals efficiently and effectively.",
  "original_description": "A simple web app"
}
```

#### Generate Features
Generate a list of suggested features based on project information.

```http
POST /ai/generate-features
Content-Type: application/json
```

**Request Body:**
```json
{
  "project_name": "My Web App",
  "description": "A social media platform",
  "project_type": "webapp",
  "technologies": ["React", "Express", "PostgreSQL"]
}
```

**Response:**
```json
{
  "success": true,
  "features": [
    "User authentication and profiles",
    "Real-time messaging",
    "Post creation and sharing",
    "Like and comment system",
    "Responsive design",
    "Dark mode support"
  ]
}
```

#### Improve Installation Instructions
Enhance installation instructions using AI.

```http
POST /ai/improve-installation
Content-Type: application/json
```

**Request Body:**
```json
{
  "project_name": "My React App",
  "current_installation": "npm install",
  "technologies": ["React", "TypeScript"],
  "project_type": "webapp"
}
```

**Response:**
```json
{
  "success": true,
  "improved_installation": "## Installation\n\n### Prerequisites\n- Node.js (v16.0.0 or higher)\n- npm or yarn\n\n### Steps\n```bash\n# Clone the repository\ngit clone https://github.com/user/my-react-app.git\n\n# Navigate to project directory\ncd my-react-app\n\n# Install dependencies\nnpm install\n\n# Start development server\nnpm start\n```",
  "original_installation": "npm install"
}
```

#### Improve Usage Instructions
Enhance usage instructions using AI.

```http
POST /ai/improve-usage
Content-Type: application/json
```

**Request Body:**
```json
{
  "project_name": "My Library",
  "current_usage": "import lib from 'my-lib'",
  "technologies": ["JavaScript", "TypeScript"],
  "project_type": "library",
  "features": ["Data validation", "Type checking"]
}
```

**Response:**
```json
{
  "success": true,
  "improved_usage": "## Usage\n\n### Basic Usage\n```javascript\nimport MyLibrary from 'my-library';\n\n// Initialize the library\nconst lib = new MyLibrary();\n\n// Validate data\nconst result = lib.validate(data);\nconsole.log(result);\n```\n\n### Advanced Usage\n```javascript\n// With TypeScript support\nimport { MyLibrary, ValidationOptions } from 'my-library';\n\nconst options: ValidationOptions = {\n  strict: true,\n  allowEmpty: false\n};\n\nconst lib = new MyLibrary(options);\n```",
  "original_usage": "import lib from 'my-lib'"
}
```

### GitHub Integration

#### Get Repository Information
Extract information from a GitHub repository.

```http
POST /github/repo-info
Content-Type: application/json
```

**Request Body:**
```json
{
  "github_url": "https://github.com/user/repository",
  "access_token": "optional_github_token"
}
```

**Response:**
```json
{
  "success": true,
  "repo_info": {
    "name": "repository",
    "description": "Repository description",
    "license": "MIT",
    "contributors": ["user1", "user2"],
    "languages": ["JavaScript", "CSS", "HTML"],
    "stars": 150,
    "forks": 25,
    "issues": 5,
    "homepage": "https://user.github.io/repository",
    "topics": ["web", "javascript", "react"],
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-09-11T00:00:00Z"
  }
}
```

#### Update Repository README
Push a generated README file to a GitHub repository.

```http
POST /github/update-readme
Content-Type: application/json
```

**Request Body:**
```json
{
  "github_url": "https://github.com/user/repository",
  "access_token": "github_personal_access_token",
  "readme_content": "# My Project\n\nProject description...",
  "commit_message": "Update README.md via ReadmeMagic"
}
```

**Response:**
```json
{
  "success": true,
  "message": "README.md updated successfully",
  "commit_url": "https://github.com/user/repository/commit/abc123"
}
```

#### Validate GitHub Token
Verify if a GitHub access token is valid.

```http
POST /github/validate-token
Content-Type: application/json
```

**Request Body:**
```json
{
  "access_token": "github_personal_access_token"
}
```

**Response:**
```json
{
  "success": true,
  "valid": true,
  "user": {
    "login": "username",
    "name": "User Name",
    "email": "user@example.com",
    "avatar_url": "https://avatars.githubusercontent.com/u/123456"
  }
}
```

## Error Codes

| Code | Description |
|------|-------------|
| `INVALID_REQUEST` | Request body is malformed or missing required fields |
| `TEMPLATE_NOT_FOUND` | Specified template ID does not exist |
| `AI_SERVICE_ERROR` | OpenAI API is unavailable or returned an error |
| `GITHUB_API_ERROR` | GitHub API returned an error |
| `INVALID_TOKEN` | GitHub access token is invalid or expired |
| `REPO_NOT_FOUND` | GitHub repository not found or private |
| `RATE_LIMIT_EXCEEDED` | API rate limit exceeded |

## Rate Limits

- **General API**: 100 requests per minute per IP
- **AI Enhancement**: 20 requests per minute per IP
- **GitHub Integration**: 60 requests per hour per token (GitHub's limit)

## Examples

### Complete Workflow Example

```javascript
// 1. Get available templates
const templatesResponse = await fetch('/api/readme/templates');
const { templates } = await templatesResponse.json();

// 2. Enhance project description with AI
const enhanceResponse = await fetch('/api/ai/enhance-description', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    project_name: 'My Web App',
    description: 'A simple web application',
    project_type: 'webapp',
    technologies: ['React', 'Node.js']
  })
});
const { enhanced_description } = await enhanceResponse.json();

// 3. Generate features
const featuresResponse = await fetch('/api/ai/generate-features', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    project_name: 'My Web App',
    description: enhanced_description,
    project_type: 'webapp'
  })
});
const { features } = await featuresResponse.json();

// 4. Generate README
const readmeResponse = await fetch('/api/readme/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    name: 'My Web App',
    description: enhanced_description,
    features: features,
    template: 'webapp',
    license: 'MIT'
  })
});
const { readme } = await readmeResponse.json();

console.log(readme);
```

### GitHub Integration Example

```javascript
// 1. Validate GitHub token
const tokenResponse = await fetch('/api/github/validate-token', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    access_token: 'your_github_token'
  })
});

if (tokenResponse.ok) {
  // 2. Get repository information
  const repoResponse = await fetch('/api/github/repo-info', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      github_url: 'https://github.com/user/repo',
      access_token: 'your_github_token'
    })
  });
  
  const { repo_info } = await repoResponse.json();
  
  // 3. Generate README based on repo info
  const readmeResponse = await fetch('/api/readme/generate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      name: repo_info.name,
      description: repo_info.description,
      license: repo_info.license,
      contributors: repo_info.contributors,
      template: 'opensource'
    })
  });
  
  const { readme } = await readmeResponse.json();
  
  // 4. Update repository README
  const updateResponse = await fetch('/api/github/update-readme', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      github_url: 'https://github.com/user/repo',
      access_token: 'your_github_token',
      readme_content: readme,
      commit_message: 'Update README.md with ReadmeMagic'
    })
  });
}
```

## SDK and Libraries

### JavaScript/Node.js SDK

```bash
npm install readmemagic-sdk
```

```javascript
import ReadmeMagic from 'readmemagic-sdk';

const client = new ReadmeMagic({
  baseURL: 'http://localhost:5002/api',
  githubToken: 'your_github_token' // optional
});

// Generate README
const readme = await client.generateReadme({
  name: 'My Project',
  description: 'Project description',
  template: 'basic'
});

// Enhance with AI
const enhanced = await client.enhanceDescription({
  projectName: 'My Project',
  description: 'Simple description',
  projectType: 'webapp'
});
```

### Python SDK

```bash
pip install readmemagic-python
```

```python
from readmemagic import ReadmeMagicClient

client = ReadmeMagicClient(
    base_url='http://localhost:5002/api',
    github_token='your_github_token'  # optional
)

# Generate README
readme = client.generate_readme(
    name='My Project',
    description='Project description',
    template='basic'
)

# Enhance with AI
enhanced = client.enhance_description(
    project_name='My Project',
    description='Simple description',
    project_type='webapp'
)
```

## Webhooks

ReadmeMagic supports webhooks for real-time notifications when README files are generated or updated.

### Setup Webhook

```http
POST /webhooks/register
Content-Type: application/json
```

**Request Body:**
```json
{
  "url": "https://your-app.com/webhook",
  "events": ["readme.generated", "readme.updated"],
  "secret": "your_webhook_secret"
}
```

### Webhook Events

#### readme.generated
Triggered when a new README is generated.

```json
{
  "event": "readme.generated",
  "timestamp": "2024-09-11T12:00:00Z",
  "data": {
    "project_name": "My Project",
    "template": "basic",
    "readme_length": 1500
  }
}
```

#### readme.updated
Triggered when a README is updated in a GitHub repository.

```json
{
  "event": "readme.updated",
  "timestamp": "2024-09-11T12:00:00Z",
  "data": {
    "repository": "user/repo",
    "commit_url": "https://github.com/user/repo/commit/abc123"
  }
}
```

## Support

For API support and questions:
- **Documentation**: [https://docs.readmemagic.com](https://docs.readmemagic.com)
- **Issues**: [GitHub Issues](https://github.com/alqudimi-technology/readmemagic/issues)
- **Email**: api-support@alqudimi.tech

---

*This API documentation is automatically generated and kept up-to-date with the latest version of ReadmeMagic.*

