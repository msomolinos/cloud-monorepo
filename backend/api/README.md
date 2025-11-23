# Backend API

Go-based REST API for the NatureBrain cloud monorepo.

## 🚀 Quick Start

### Prerequisites

- Go 1.25 (managed via `mise`)
- Make sure you've run `mise install` to get the correct Go version

### Running Locally

#### Using Taskfile (Recommended)

```bash
# Run the server (default port 8080)
task api:run

# Run on a custom port
task api:run PORT=3000

# Build and run
task api:run:build PORT=3000

# Development mode with auto-reload
task api:dev PORT=3000
```

#### Using Go directly

```bash
# Navigate to the API directory
cd backend/api

# Download dependencies
go mod download

# Run the server
go run main.go
```

The server will start on port `8080` by default. You can override this by setting the `PORT` environment variable:

```bash
PORT=3000 go run main.go
```

### Testing the API

```bash
# Health check
curl http://localhost:8080/health

# Root endpoint
curl http://localhost:8080/

# API v1 root
curl http://localhost:8080/api/v1/
```

## 📁 Project Structure

```
backend/api/
├── main.go              # Application entry point
├── go.mod               # Go module definition
├── go.sum               # Dependency checksums (generated)
├── handlers/            # HTTP request handlers
│   ├── health.go        # Health check handler
│   └── api.go           # API handlers
├── middleware/          # HTTP middleware
│   └── middleware.go    # Logging and CORS middleware
└── routes/              # Route definitions
    └── routes.go        # Route registration
```

## 🛠️ Development

### Building

```bash
go build -o bin/api main.go
```

### Running Tests

```bash
go test ./...
```

### Formatting Code

```bash
go fmt ./...
```

### Linting

```bash
# Install golangci-lint if needed
go install github.com/golangci/golangci-lint/cmd/golangci-lint@latest

# Run linter
golangci-lint run
```

## 📦 Dependencies

- [gorilla/mux](https://github.com/gorilla/mux) - HTTP router and URL matcher

## 🔧 Configuration

The API can be configured using environment variables or Taskfile parameters:

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT`   | `8080`  | Server port |

### Using Taskfile

When using Taskfile commands, you can pass the PORT as a parameter:

```bash
# Run on default port (8080)
task api:run

# Run on custom port
task api:run PORT=3000

# Health check on custom port
task api:health PORT=3000
```

### Using Environment Variables

When running Go directly, use environment variables:

```bash
PORT=3000 go run main.go
```

## 🏗️ Architecture

- **Handlers**: Handle HTTP requests and responses
- **Middleware**: Cross-cutting concerns (logging, CORS, etc.)
- **Routes**: Define API endpoints and route handlers
- **Graceful Shutdown**: Server handles SIGINT/SIGTERM for clean shutdown

## 📝 Adding New Endpoints

1. Create a handler function in `handlers/`
2. Register the route in `routes/routes.go`
3. Follow the existing patterns for consistency

Example:

```go
// handlers/users.go
func GetUsersHandler(w http.ResponseWriter, r *http.Request) {
    // Handler implementation
}

// routes/routes.go
v1.HandleFunc("/users", handlers.GetUsersHandler).Methods("GET")
```

## 🐳 Docker

### Building the Docker Image

```bash
# Build the image
docker build -t backend-api:latest .

# Build with custom tag
docker build -t backend-api:v1.0.0 .
```

### Running with Docker

```bash
# Run on default port (8080)
docker run -p 8080:8080 backend-api:latest

# Run on custom port
docker run -p 3000:8080 -e PORT=8080 backend-api:latest

# Run in detached mode
docker run -d -p 8080:8080 --name api backend-api:latest
```

### Docker Compose

You can also use Docker Compose for local development:

```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8080:8080"
    environment:
      - PORT=8080
```

## 🚢 Deployment

This API is designed to be deployed on GCP (Cloud Run, GKE, etc.). The infrastructure is managed via Pulumi in the `infra/` directory.

### Cloud Run Deployment

The Dockerfile is optimized for Cloud Run:
- Multi-stage build for smaller image size
- Non-root user for security
- Health check endpoint included
- Statically linked binary (no CGO dependencies)

## 📚 Additional Resources

- [Go Documentation](https://golang.org/doc/)
- [Gorilla Mux Documentation](https://github.com/gorilla/mux)

