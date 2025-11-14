# User Authentication with Iris Recognition

A FastAPI-based user authentication system that uses iris biometric recognition through the **IriShield USB MK 2120U** device. The system provides secure user authentication by capturing and matching iris patterns, with data stored in MongoDB.

## 🚀 Quick Start

**New to this project?** Check out the [Quick Start Guide](QUICKSTART.md) to get up and running in minutes!

## Features

- 🔐 **Iris-based Authentication**: Secure biometric authentication using iris patterns
- 👥 **User Management**: Register, login, and manage user accounts
- 🎯 **Template Enrollment**: Enroll user iris templates for authentication
- 🔍 **Pattern Matching**: Match captured iris patterns against stored templates
- 💾 **MongoDB Integration**: Store user data and iris templates in MongoDB
- 🚀 **FastAPI Framework**: Modern, fast, and async REST API
- 🔑 **JWT Authentication**: Secure token-based authentication
- 📝 **API Documentation**: Auto-generated OpenAPI/Swagger documentation

## Hardware Requirements

- **IriShield USB MK 2120U** - Iris recognition device
- USB port for device connection

## Software Requirements

- Python 3.8 or higher
- MongoDB 4.0 or higher
- IriShield SDK (for production use with actual device)

## Project Structure

```
user-authentication-with-iris-recognition/
├── app/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── database.py          # MongoDB configuration
│   │   └── settings.py          # Application settings
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py              # User and iris template models
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── user.py              # Pydantic schemas for request/response
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── users.py             # User management endpoints
│   │   └── iris.py              # Iris authentication endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth.py              # Authentication service
│   │   ├── iris_device.py       # Iris device interface
│   │   ├── iris_auth_service.py # Iris authentication logic
│   │   └── user_service.py      # User management service
│   └── utils/
│       └── __init__.py
├── main.py                       # FastAPI application entry point
├── requirements.txt              # Python dependencies
├── .env.example                  # Example environment variables
├── .gitignore                   # Git ignore file
└── README.md                     # This file
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/k1zlt/user-authentication-with-iris-recognition.git
cd user-authentication-with-iris-recognition
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy `.env.example` to `.env` and update the configuration:

```bash
cp .env.example .env
```

Edit `.env` file:

```env
# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=iris_auth_db

# JWT Configuration
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application Configuration
APP_NAME=Iris Authentication System
APP_VERSION=1.0.0
DEBUG=True

# Iris Device Configuration
IRIS_DEVICE_TIMEOUT=10
IRIS_MATCHING_THRESHOLD=0.85
```

### 5. Start MongoDB

Make sure MongoDB is running:

```bash
# Using Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest

# Or start your local MongoDB service
sudo systemctl start mongodb
```

### 6. Run the Application

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the application is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### User Management

#### Register User
```http
POST /users/register
Content-Type: application/json

{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword123",
  "full_name": "John Doe"
}
```

#### Login User
```http
POST /users/login
Content-Type: application/json

{
  "username": "johndoe"
}
```

#### Get User
```http
GET /users/{username}
```

#### Delete User
```http
DELETE /users/{username}
```

### Iris Authentication

#### Enroll Iris Template
```http
POST /iris/enroll
Content-Type: application/json

{
  "username": "johndoe"
}
```

This endpoint:
1. Captures the iris pattern using the IriShield device
2. Extracts the iris template
3. Stores the template in MongoDB for the specified user

#### Authenticate with Iris
```http
POST /iris/authenticate
Content-Type: application/json

{}
```

This endpoint:
1. Captures the iris pattern using the IriShield device
2. Matches it against all enrolled templates
3. Returns an access token if a match is found

#### Verify User Iris
```http
POST /iris/verify/{username}
```

This endpoint:
1. Captures the iris pattern
2. Verifies it against the stored template for the specified user
3. Returns the match score

### Health Check

```http
GET /health
```

## Usage Flow

### 1. Register a New User

```bash
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "password": "securepass123",
    "full_name": "Alice Smith"
  }'
```

### 2. Enroll User's Iris

```bash
curl -X POST "http://localhost:8000/iris/enroll" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice"
  }'
```

Follow the prompts to position your eye in front of the IriShield scanner.

### 3. Authenticate Using Iris

```bash
curl -X POST "http://localhost:8000/iris/authenticate" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The system will:
- Capture your iris pattern
- Match it against enrolled templates
- Return your identity and an access token

## IriShield Device Integration

### Mock Implementation

The current implementation includes a **mock iris device** for development and testing purposes. The mock implementation simulates:
- Device connection/disconnection
- Iris image capture
- Template extraction
- Template matching

### Production Implementation

For production use with an actual **IriShield USB MK 2120U** device:

1. **Install the IriShield SDK** from the manufacturer
2. **Update** `app/services/iris_device.py` to use the actual SDK:

```python
# Replace mock implementations with actual SDK calls:

import IriShieldSDK  # Import the actual SDK

def connect(self):
    self.device_handle = IriShieldSDK.Initialize()
    
def capture_iris(self):
    image_data = IriShieldSDK.CaptureIris(self.device_handle, self.timeout)
    return np.frombuffer(image_data, dtype=np.uint8)
    
def extract_template(self, iris_image):
    return IriShieldSDK.ExtractTemplate(self.device_handle, iris_image)
    
def match_templates(self, template1, template2):
    score = IriShieldSDK.MatchTemplates(template1, template2)
    return (score >= self.threshold, score)
```

## Security Considerations

- **Change the SECRET_KEY**: Update the JWT secret key in production
- **Use HTTPS**: Enable HTTPS for production deployment
- **Secure MongoDB**: Configure MongoDB authentication and access controls
- **Rate Limiting**: Implement rate limiting to prevent brute-force attacks
- **Template Security**: Iris templates are stored securely in MongoDB
- **Access Control**: Implement proper authorization for sensitive endpoints

## Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Code Formatting

```bash
# Install formatting tools
pip install black isort

# Format code
black .
isort .
```

## Troubleshooting

### MongoDB Connection Issues

```bash
# Check if MongoDB is running
sudo systemctl status mongodb

# Check MongoDB connection
mongosh --eval "db.adminCommand('ping')"
```

### Iris Device Issues

- Ensure the IriShield USB MK 2120U is properly connected
- Check USB permissions
- Verify SDK installation
- Check device logs

### Common Errors

**Error: "Device not connected"**
- Solution: Ensure the iris device is connected and initialized

**Error: "User not found"**
- Solution: Register the user before enrolling iris template

**Error: "No users with enrolled iris templates found"**
- Solution: Enroll at least one user's iris template before authentication

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Open an issue on GitHub
- Contact: k1zlt

## Acknowledgments

- FastAPI framework
- MongoDB database
- IriShield USB MK 2120U device by Iris ID Systems

---

**Note**: This implementation includes a mock iris device for development. For production use with actual hardware, you need to integrate the IriShield SDK from the manufacturer.