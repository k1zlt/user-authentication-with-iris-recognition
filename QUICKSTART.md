# Quick Start Guide

This guide will help you get the Iris Authentication System up and running in minutes.

## Prerequisites

- Python 3.8 or higher
- Docker and Docker Compose (for MongoDB)
- Git

## Step 1: Clone the Repository

```bash
git clone https://github.com/k1zlt/user-authentication-with-iris-recognition.git
cd user-authentication-with-iris-recognition
```

## Step 2: Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env if needed (optional for local development)
```

## Step 4: Start MongoDB

```bash
# Using Docker Compose (recommended)
docker-compose up -d

# Verify MongoDB is running
docker ps
```

MongoDB will be available at:
- **MongoDB**: `localhost:27017`
- **Mongo Express** (Web UI): `http://localhost:8081`

## Step 5: Run the Application

```bash
python main.py
```

The API will be available at:
- **API**: `http://localhost:8000`
- **API Docs**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Step 6: Try the API

### Option 1: Using the Interactive API Documentation

1. Open your browser to `http://localhost:8000/docs`
2. Try the endpoints interactively

### Option 2: Using the Example Script

```bash
# In a new terminal (keep the server running)
pip install requests
python example_usage.py
```

### Option 3: Using cURL

```bash
# Register a user
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "password": "SecurePass123!",
    "full_name": "Alice Smith"
  }'

# Enroll iris template
curl -X POST "http://localhost:8000/iris/enroll" \
  -H "Content-Type: application/json" \
  -d '{"username": "alice"}'

# Authenticate with iris
curl -X POST "http://localhost:8000/iris/authenticate" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Running Tests

```bash
# Install test dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/ -v
```

## Using Make Commands

If you have `make` installed:

```bash
make install      # Install dependencies
make run          # Run the application
make test         # Run tests
make docker-up    # Start MongoDB
make docker-down  # Stop MongoDB
```

## Troubleshooting

### MongoDB Connection Error

If you get a MongoDB connection error:

1. Check if MongoDB is running:
   ```bash
   docker ps
   ```

2. Check MongoDB logs:
   ```bash
   docker logs iris_auth_mongodb
   ```

3. Restart MongoDB:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

### Port Already in Use

If port 8000 or 27017 is already in use:

1. Change the port in the code or docker-compose.yml
2. Or stop the process using the port:
   ```bash
   # Find process using port 8000
   lsof -i :8000
   # Kill the process
   kill -9 <PID>
   ```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API documentation at `http://localhost:8000/docs`
- Check the [tests](tests/) directory for examples
- For production deployment, integrate the actual IriShield SDK

## Need Help?

- Check the [README.md](README.md) for detailed information
- Open an issue on GitHub
- Review the API documentation at `/docs`

Happy coding! 🚀
