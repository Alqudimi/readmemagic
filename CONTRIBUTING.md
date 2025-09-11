# Contributing to ReadmeMagic

Thank you for your interest in contributing to ReadmeMagic! We welcome contributions from the community and are grateful for your support.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contributing Guidelines](#contributing-guidelines)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting](#issue-reporting)
- [Development Workflow](#development-workflow)
- [Testing](#testing)
- [Documentation](#documentation)
- [Community](#community)

## Code of Conduct

This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code. Please report unacceptable behavior to conduct@alqudimi.tech.

## Getting Started

### Ways to Contribute

- **Bug Reports**: Help us identify and fix bugs
- **Feature Requests**: Suggest new features or improvements
- **Code Contributions**: Submit bug fixes or new features
- **Documentation**: Improve our documentation
- **Testing**: Help test new features and bug fixes
- **Design**: Contribute to UI/UX improvements
- **Translation**: Help translate the application

### Prerequisites

Before contributing, make sure you have:

- **Git**: Version control system
- **Node.js**: v18.0.0 or higher
- **Python**: v3.8 or higher
- **GitHub Account**: For submitting contributions

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/Alqudimi/readmemagic.git
cd readmemagic

# Add upstream remote
git remote add upstream https://github.com/Alqudimi/readmemagic.git
```

### 2. Environment Setup

```bash
# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies

# Frontend setup
cd ../frontend
npm install
```

### 3. Environment Variables

```bash
# Backend (.env)
cp .env.example .env
# Edit .env with your configuration

# Frontend (.env)
cp .env.example .env
# Edit .env with your configuration
```

### 4. Start Development Servers

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
python src/main.py

# Terminal 2 - Frontend
cd frontend
npm run dev
```

## Contributing Guidelines

### Branch Naming Convention

Use descriptive branch names with prefixes:

- `feature/` - New features
- `bugfix/` - Bug fixes
- `hotfix/` - Critical fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test improvements

Examples:
```bash
git checkout -b feature/ai-content-enhancement
git checkout -b bugfix/template-rendering-issue
git checkout -b docs/api-documentation-update
```

### Commit Message Format

Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(ai): add content enhancement with OpenAI integration

fix(templates): resolve template rendering issue with special characters

docs(api): update API documentation with new endpoints

test(backend): add unit tests for README generation
```

### Code Style

#### Python (Backend)
- Follow [PEP 8](https://pep8.org/) style guide
- Use [Black](https://black.readthedocs.io/) for code formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Use type hints where appropriate

```bash
# Format code
black src/
isort src/

# Lint code
flake8 src/
mypy src/
```

#### JavaScript/React (Frontend)
- Follow [Airbnb JavaScript Style Guide](https://github.com/airbnb/javascript)
- Use [Prettier](https://prettier.io/) for code formatting
- Use [ESLint](https://eslint.org/) for linting

```bash
# Format code
npm run format

# Lint code
npm run lint
npm run lint:fix
```

### File Structure

When adding new files, follow the existing structure:

```
backend/
├── src/
│   ├── routes/          # API route handlers
│   ├── models/          # Database models
│   ├── services/        # Business logic
│   ├── utils/           # Utility functions
│   └── tests/           # Test files
frontend/
├── src/
│   ├── components/      # React components
│   ├── hooks/          # Custom React hooks
│   ├── services/       # API services
│   ├── utils/          # Utility functions
│   └── __tests__/      # Test files
```

## Pull Request Process

### 1. Prepare Your Changes

```bash
# Sync with upstream
git fetch upstream
git checkout main
git merge upstream/main

# Create feature branch
git checkout -b feature/your-feature-name

# Make your changes
# ... code changes ...

# Test your changes
npm test  # Frontend
python -m pytest  # Backend
```

### 2. Commit Your Changes

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: add new feature description"

# Push to your fork
git push origin feature/your-feature-name
```

### 3. Create Pull Request

1. Go to your fork on GitHub
2. Click "New Pull Request"
3. Select your feature branch
4. Fill out the PR template
5. Submit the pull request

### Pull Request Template

```markdown
## Description
Brief description of changes made.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] Added tests for new functionality
- [ ] Manual testing completed

## Screenshots (if applicable)
Add screenshots to help explain your changes.

## Checklist
- [ ] My code follows the style guidelines
- [ ] I have performed a self-review of my code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
```

### Review Process

1. **Automated Checks**: CI/CD pipeline runs tests and linting
2. **Code Review**: Maintainers review your code
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, your PR will be merged

## Issue Reporting

### Bug Reports

Use the bug report template:

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. iOS]
 - Browser [e.g. chrome, safari]
 - Version [e.g. 22]

**Additional context**
Add any other context about the problem here.
```

### Feature Requests

Use the feature request template:

```markdown
**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is.

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.
```

## Development Workflow

### 1. Planning

- Check existing issues and PRs
- Discuss major changes in issues first
- Break down large features into smaller tasks

### 2. Development

- Write clean, readable code
- Follow established patterns
- Add appropriate comments
- Consider performance implications

### 3. Testing

- Write unit tests for new functionality
- Update existing tests if needed
- Test manually in different browsers
- Verify accessibility compliance

### 4. Documentation

- Update README if needed
- Add/update API documentation
- Include inline code comments
- Update changelog

## Testing

### Backend Testing

```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=src

# Run specific test file
python -m pytest tests/test_readme_generation.py

# Run with verbose output
python -m pytest -v
```

### Frontend Testing

```bash
# Run all tests
npm test

# Run with coverage
npm run test:coverage

# Run specific test file
npm test -- --testPathPattern=components/ReadmeGenerator

# Run in watch mode
npm test -- --watch
```

### Integration Testing

```bash
# Start both servers
npm run dev:backend &
npm run dev:frontend &

# Run integration tests
npm run test:integration
```

## Documentation

### API Documentation

- Use OpenAPI/Swagger specifications
- Include request/response examples
- Document error codes and responses
- Keep documentation up-to-date with code changes

### Code Documentation

- Use docstrings for Python functions
- Use JSDoc for JavaScript functions
- Document complex algorithms
- Explain business logic

### User Documentation

- Update user guides for new features
- Include screenshots and examples
- Write clear, step-by-step instructions
- Consider different user skill levels

## Community

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General discussions and questions
- **Email**: development@alqudimi.tech for private matters

### Getting Help

- Check existing documentation
- Search through issues and discussions
- Ask questions in GitHub Discussions
- Contact maintainers if needed

### Recognition

Contributors are recognized in:
- README.md contributors section
- Release notes
- Annual contributor appreciation posts

## Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Checklist

- [ ] Update version numbers
- [ ] Update CHANGELOG.md
- [ ] Run full test suite
- [ ] Update documentation
- [ ] Create release notes
- [ ] Tag release
- [ ] Deploy to production

## License

By contributing to ReadmeMagic, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to ReadmeMagic! Your efforts help make this project better for everyone.

For questions about contributing, contact: contributors@alqudimi.tech

