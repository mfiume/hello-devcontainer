# Hello DevContainer 👋

A simple "Hello World" application demonstrating the [Development Containers](https://containers.dev/) specification. This project shows how to create a containerized development environment that works consistently across different machines.

## 🎯 What is this?

This is a Flask web application that runs inside a **dev container** - a Docker container specifically configured for development. It demonstrates:

- ✅ Consistent development environment across machines
- ✅ Pre-configured Python tools and extensions
- ✅ Automated dependency installation
- ✅ VS Code integration with Remote Containers
- ✅ Port forwarding for web development

## 📋 Prerequisites

You'll need the following installed on your local machine:

- **Docker Desktop** (or Docker Engine + Docker Compose)
  - [Install Docker Desktop](https://www.docker.com/products/docker-desktop/)
- **Visual Studio Code**
  - [Download VS Code](https://code.visualstudio.com/)
- **VS Code Remote - Containers Extension**
  - Install from [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

## 🚀 Quick Start

### Option 1: Using VS Code (Recommended)

1. **Open the project in VS Code**
   ```bash
   cd ~/Development/hello-devcontainer
   code .
   ```

2. **Reopen in Container**
   - VS Code will detect the `.devcontainer` configuration
   - Click "Reopen in Container" when prompted
   - Or: Press `F1` → Search for "Remote-Containers: Reopen in Container"

3. **Wait for container to build**
   - First time takes 2-3 minutes to download and build
   - Subsequent starts are much faster (cached)

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   - Go to http://localhost:5000
   - You should see a colorful "Hello, DevContainer World!" page

### Option 2: Using Docker CLI

1. **Build the dev container**
   ```bash
   cd ~/Development/hello-devcontainer
   docker build -t hello-devcontainer -f .devcontainer/Dockerfile .
   ```

2. **Run the container**
   ```bash
   docker run -it --rm \
     -v $(pwd):/workspace \
     -w /workspace \
     -p 5000:5000 \
     hello-devcontainer bash
   ```

3. **Inside the container, install dependencies and run**
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

4. **Open in browser**
   - Go to http://localhost:5000

## 📁 Project Structure

```
hello-devcontainer/
├── .devcontainer/
│   ├── devcontainer.json      # Dev container configuration
│   └── Dockerfile             # Container image definition
├── app.py                     # Flask web application
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .gitignore                # Git ignore rules
```

## 🔧 Dev Container Features

The dev container includes:

- **Base**: Python 3.11
- **Tools**: git, curl, vim
- **Python packages**: Flask, pylint, black, autopep8, pytest, ipython
- **VS Code extensions**: Python, Pylance
- **Port forwarding**: Port 5000 for Flask app
- **Auto-install**: Dependencies installed automatically on container creation

## 🌐 API Endpoints

- `GET /` - Main hello world page (HTML)
- `GET /api/health` - Health check endpoint (JSON)

## 🛠️ Development

### Making Changes

1. Edit `app.py` in VS Code
2. Save the file
3. Flask auto-reloads (debug mode enabled)
4. Refresh your browser to see changes

### Running Tests

```bash
# Inside the dev container
pytest
```

### Code Formatting

```bash
# Format with black
black app.py

# Lint with pylint
pylint app.py
```

## 🎨 Customizing Your Dev Container

### Add More Tools

Edit `.devcontainer/Dockerfile`:

```dockerfile
RUN apt-get install -y your-package-here
```

### Add Python Packages

Edit `requirements.txt` and rebuild:

```bash
# In VS Code: F1 → "Remote-Containers: Rebuild Container"
```

### Add VS Code Extensions

Edit `.devcontainer/devcontainer.json`:

```json
"customizations": {
  "vscode": {
    "extensions": [
      "ms-python.python",
      "your-extension-id-here"
    ]
  }
}
```

## 📚 Learn More

- [Development Containers Specification](https://containers.dev/)
- [VS Code Remote Development](https://code.visualstudio.com/docs/remote/remote-overview)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🐛 Troubleshooting

### Container won't build

1. Make sure Docker is running
2. Check Docker Desktop settings
3. Try rebuilding: `F1` → "Remote-Containers: Rebuild Container"

### Port 5000 already in use

Stop any other services using port 5000:

```bash
# On Mac/Linux
lsof -ti:5000 | xargs kill -9
```

### Changes not reflected

1. Make sure you're editing files inside the container
2. Check Flask console for errors
3. Try restarting the Flask app

## 📄 License

This is a demonstration project - feel free to use it however you like!

## 🤝 Contributing

This is a hello world example, but feel free to:
- Add more features
- Improve the documentation
- Share your own dev container examples

## 📧 Questions?

This project demonstrates the basics of dev containers. For more advanced examples, check out:
- [VS Code Dev Container Templates](https://github.com/microsoft/vscode-dev-containers)
- [containers.dev Templates](https://containers.dev/templates)

---

**Happy Containerized Development! 🐳✨**
