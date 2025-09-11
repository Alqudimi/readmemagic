# ReadmeMagic - AI-Powered README Generator

<div align="center">
  <img src="https://img.shields.io/badge/React-18.2.0-blue?style=for-the-badge&logo=react" alt="React">
  <img src="https://img.shields.io/badge/Flask-3.0.0-green?style=for-the-badge&logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/OpenAI-GPT--3.5-orange?style=for-the-badge&logo=openai" alt="OpenAI">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</div>

<div align="center">
  <h3>馃殌 Create Professional README Files with AI Power</h3>
  <p>An intelligent web application that helps developers generate comprehensive, professional README.md files for their projects using artificial intelligence and customizable templates.</p>
</div>

## 馃搵 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Contributing](#-contributing)
- [License](#-license)
- [Support](#-support)
- [Acknowledgments](#-acknowledgments)

## 鉁� Features

### Core Features
- **馃 AI-Powered Content Generation**: Leverage OpenAI GPT-3.5 to automatically generate project descriptions, features, and documentation
- **馃摑 Multiple Templates**: Choose from various pre-built templates (Basic, Library/Package, Web Application, Open Source)
- **馃帹 Real-time Preview**: See your README.md file as you build it with live markdown rendering
- **馃摫 Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **馃敡 Customizable Templates**: Create and modify templates to match your project needs

### Advanced Features
- **馃悪 GitHub Integration**: 
  - Import project information directly from GitHub repositories
  - Push generated README files back to your repositories
  - Validate GitHub access tokens
- **馃幆 Smart Content Enhancement**:
  - AI-powered description improvement
  - Automatic feature suggestion based on project type
  - Installation and usage instructions generation
- **馃捑 Export Options**: Download README files in multiple formats
- **馃寪 Offline Support**: Core functionality works without internet connection
- **馃敀 Privacy-First**: All data processing happens locally when possible

## 馃幀 Demo

### Live Application
Visit our live demo at: [ReadmeMagic Demo](https://readmemagic.com)

### Screenshots

#### Main Interface
![Main Interface](docs/screenshots/main-interface.png)

#### Template Selection
![Template Selection](docs/screenshots/template-selection.png)

#### AI Enhancement
![AI Enhancement](docs/screenshots/ai-enhancement.png)

## 馃殌 Installation

### Prerequisites
- Node.js (v18.0.0 or higher)
- Python (v3.8 or higher)
- npm or yarn package manager
- Git

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/Alqudimi/readmemagic.git
   cd readmemagic
   ```

2. **Setup Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

3. **Setup Backend**
   ```bash
   cd ../backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   ```bash
   # Create .env file in backend directory
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   ```

5. **Start the Backend Server**
   ```bash
   python src/main.py
   ```

6. **Access the Application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5002

### Docker Installation (Alternative)

```bash
# Build and run with Docker Compose
docker-compose up --build

# Access the application
# Frontend: http://localhost:3000
# Backend: http://localhost:5000
```

## 馃摉 Usage

### Basic Usage

1. **Project Information**
   - Enter your project name, description, and basic details
   - Add GitHub URL for automatic information extraction
   - Specify license type and contributors

2. **Template Selection**
   - Choose from available templates or create custom ones
   - Preview templates before applying
   - Modify template content as needed

3. **AI Enhancement**
   - Use AI to improve project descriptions
   - Generate feature lists automatically
   - Enhance installation and usage instructions

4. **Generate and Export**
   - Preview your README in real-time
   - Download the generated file
   - Push directly to GitHub (with proper authentication)

### Advanced Usage

#### Custom Templates
```javascript
// Create custom template
const customTemplate = {
  id: 'custom',
  name: 'My Custom Template',
  content: `# {{projectName}}
  
{{description}}

## Custom Section
{{customField}}

---
*Generated with ReadmeMagic*`
}
```

#### API Integration
```javascript
// Generate README via API
const response = await fetch('/api/readme/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    name: 'My Project',
    description: 'Project description',
    template: 'basic'
  })
})
```

## 馃摎 API Documentation

### Base URL
```
http://localhost:5002/api
```

### Endpoints

#### README Generation
```http
POST /readme/generate
Content-Type: application/json

{
  "name": "Project Name",
  "description": "Project description",
  "license": "MIT",
  "template": "basic",
  "features": ["Feature 1", "Feature 2"],
  "installation": "npm install",
  "usage": "npm start"
}
```

#### Template Management
```http
GET /readme/templates
```

#### AI Enhancement
```http
POST /ai/enhance-description
Content-Type: application/json

{
  "project_name": "My Project",
  "description": "Current description",
  "project_type": "webapp"
}
```

#### GitHub Integration
```http
POST /github/repo-info
Content-Type: application/json

{
  "github_url": "https://github.com/user/repo",
  "access_token": "optional_token"
}
```

### Response Format
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully"
}
```

## 馃彈锔� Project Structure

```
ReadmeMagic/
鈹溾攢鈹� frontend/                 # React frontend application
鈹�   鈹溾攢鈹� public/              # Static assets
鈹�   鈹溾攢鈹� src/                 # Source code
鈹�   鈹�   鈹溾攢鈹� components/      # React components
鈹�   鈹�   鈹溾攢鈹� hooks/          # Custom React hooks
鈹�   鈹�   鈹溾攢鈹� utils/          # Utility functions
鈹�   鈹�   鈹斺攢鈹� styles/         # CSS and styling
鈹�   鈹溾攢鈹� package.json        # Frontend dependencies
鈹�   鈹斺攢鈹� vite.config.js      # Vite configuration
鈹溾攢鈹� backend/                 # Flask backend application
鈹�   鈹溾攢鈹� src/                # Source code
鈹�   鈹�   鈹溾攢鈹� routes/         # API route handlers
鈹�   鈹�   鈹溾攢鈹� models/         # Database models
鈹�   鈹�   鈹溾攢鈹� utils/          # Utility functions
鈹�   鈹�   鈹斺攢鈹� main.py         # Application entry point
鈹�   鈹溾攢鈹� requirements.txt    # Python dependencies
鈹�   鈹斺攢鈹� venv/              # Virtual environment
鈹溾攢鈹� docs/                   # Documentation
鈹�   鈹溾攢鈹� api/               # API documentation
鈹�   鈹溾攢鈹� screenshots/       # Application screenshots
鈹�   鈹斺攢鈹� guides/           # User guides
鈹溾攢鈹� tests/                 # Test files
鈹�   鈹溾攢鈹� frontend/         # Frontend tests
鈹�   鈹斺攢鈹� backend/          # Backend tests
鈹溾攢鈹� docker-compose.yml    # Docker configuration
鈹溾攢鈹� README.md            # This file
鈹斺攢鈹� LICENSE             # MIT License
```

## 馃洜锔� Technologies Used

### Frontend
- **React 18.2.0**: Modern UI library with hooks and functional components
- **Vite**: Fast build tool and development server
- **Tailwind CSS**: Utility-first CSS framework for styling
- **Lucide React**: Beautiful icon library
- **Axios**: HTTP client for API communication

### Backend
- **Flask 3.0.0**: Lightweight Python web framework
- **Flask-CORS**: Cross-origin resource sharing support
- **OpenAI API**: GPT-3.5 integration for AI features
- **Requests**: HTTP library for external API calls
- **SQLAlchemy**: Database ORM (optional)

### Development Tools
- **ESLint**: JavaScript linting
- **Prettier**: Code formatting
- **Jest**: Testing framework
- **Docker**: Containerization
- **GitHub Actions**: CI/CD pipeline

## 馃 Contributing

We welcome contributions from the community! Please follow these steps:

### Getting Started
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass (`npm test` and `python -m pytest`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Guidelines
- Follow the existing code style and conventions
- Write clear, descriptive commit messages
- Add documentation for new features
- Include tests for bug fixes and new features
- Update the README if needed

### Code of Conduct
This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). Please read it before contributing.

## 馃搫 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 Alqudimi Technology

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 馃啒 Support

### Getting Help
- **Documentation**: Check our [comprehensive documentation](docs/)
- **Issues**: Report bugs or request features on [GitHub Issues](https://github.com/alqudimi-technology/readmemagic/issues)
- **Discussions**: Join community discussions on [GitHub Discussions](https://github.com/alqudimi-technology/readmemagic/discussions)
- **Email**: Contact us at support@alqudimi.tech

### FAQ

**Q: Do I need an OpenAI API key?**
A: The AI features require an OpenAI API key, but the basic functionality works without it.

**Q: Can I use this for commercial projects?**
A: Yes, ReadmeMagic is released under the MIT license and can be used for commercial purposes.

**Q: How do I add custom templates?**
A: You can create custom templates through the template editor or by modifying the template files directly.

**Q: Is my data secure?**
A: Yes, we prioritize privacy. Most processing happens locally, and we don't store your project data.

## 馃檹 Acknowledgments

- **OpenAI** for providing the GPT-3.5 API that powers our AI features
- **React Team** for the excellent frontend framework
- **Flask Community** for the lightweight and flexible backend framework
- **Tailwind CSS** for the beautiful and responsive design system
- **All Contributors** who have helped improve this project

### Special Thanks
- The open-source community for inspiration and best practices
- Beta testers who provided valuable feedback
- Documentation contributors who helped make this project accessible

---

<div align="center">
  <p><strong>Made with 鉂わ笍 by <a href="https://alqudimi.tech">Alqudimi Technology</a></strong></p>
  <p>漏 2024 Alqudimi Technology. All rights reserved.</p>
  
  <a href="https://github.com/alqudimi-technology/readmemagic">猸� Star this project</a> |
  <a href="https://github.com/alqudimi-technology/readmemagic/issues">馃悰 Report Bug</a> |
  <a href="https://github.com/alqudimi-technology/readmemagic/issues">馃挕 Request Feature</a>
</div>

