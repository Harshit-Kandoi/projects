# Keycloak Web Application

A complete Python Flask web application demonstrating secure authentication with Keycloak, featuring OAuth 2.0 & OpenID Connect protocols, user registration, and session management.

## 🚀 Project Overview

This project demonstrates a secure web application using **Keycloak** for authentication and authorization, integrated with a **Flask** web application. The application uses Keycloak's built-in registration system for user management.

## ✨ Key Features

- ✅ **Secure OAuth 2.0 & OpenID Connect authentication**
- ✅ **Keycloak's default registration UI** (no custom forms)
- ✅ **User profile management**
- ✅ **Protected routes and dashboard**
- ✅ **Docker containerized setup**
- ✅ **PostgreSQL database integration**
- ✅ **Proper session management with clean logout**
- ✅ **Multi-user support with no session crossover**

### Security Features Implemented

1. **OAuth 2.0 Authorization Code Flow**
2. **CSRF Protection** via Keycloak
3. **Secure Token Storage** in Flask sessions
4. **Route Protection** with decorators
5. **Brute Force Protection** enabled in realm
6. **Email Verification** capability

## 📋 Prerequisites

Before starting the demo, ensure you have:

- **Docker Desktop** installed and running
- **Web browser** (Chrome, Firefox, Edge, etc.)
- **PowerShell** (Windows) - Already available in your system

---

# 🚀 Quick Start & Demo Guide

## Step 1: Start the Application

```bash
# Navigate to project directory
cd keycloak

# Start all services (Keycloak, PostgreSQL, Flask app)
docker-compose up -d --build

# Wait 30-60 seconds for services to initialize
```

## Step 2: Access URLs

| Service | URL | Credentials |
|---------|-----|-------------|
| **🏠 Web Application** | **http://localhost:5000** | Register new user |
| **🔐 Keycloak Admin Console** | **http://localhost:8080/admin** | admin / admin123 |
| **🏥 Health Check** | **http://localhost:5000/health** | N/A |
| **🧪 Test User** | N/A | testuser / testpass123 |

## Step 3: Verify Services

Open your browser and check:

1. **Health Check**: http://localhost:5000/health
   - Should show "healthy" status
   - Confirms Keycloak and Flask connectivity

2. **Keycloak Admin**: http://localhost:8080/admin
   - Login: `admin` / `admin123`
   - Shows the Keycloak administration interface

---

# 🎬 Demo Script - Step by Step

## 📝 Demo Flow (Perfect for Presentations)

### **Important: Start with Clean Browser State**
**Use an incognito/private browser window** to avoid cached Keycloak sessions.

### **Demo Sequence:**

#### **Step 1: Show Homepage**
- **Visit**: http://localhost:5000
- **Show**: Homepage with login/register options
- **Point out**: Clean, professional interface

#### **Step 2: Demonstrate User Registration (Keycloak's Built-in UI)**

1. **Click "Create Account"**
   - **Result**: Redirects to Keycloak's **default registration page**
   - **URL**: `http://localhost:8080/realms/webapp-realm/protocol/openid-connect/registrations`
   - **Talking Point**: "We use Keycloak's battle-tested registration UI"

2. **Fill Registration Form** (use sample details):
   ```
   First Name: Demo
   Last Name: User  
   Username: demouser
   Email: demo@example.com
   Password: DemoPass123!
   ```

3. **Submit Registration**
   - **Expected**: Redirected back to Flask application
   - **Expected**: Shows "Registration successful! Please log in with your new account."
   - **Expected**: User is on login page, NOT automatically logged in
   - **Talking Point**: "Clean registration flow - requires explicit login"

#### **Step 3: Demonstrate Login Flow**

1. **Click "Sign In"**
   - **Result**: Redirects to Keycloak's login page
   - **URL**: `http://localhost:8080/realms/webapp-realm/protocol/openid-connect/auth`
   - **Talking Point**: "OAuth 2.0 authorization code flow"

2. **Login with New User Credentials**
   - Use the credentials from Step 2
   - **Talking Point**: "Industry-standard authentication protocols"

3. **Access Protected Dashboard**
   - **Result**: Redirected to http://localhost:5000/dashboard
   - **Show**: User information retrieved from Keycloak
   - **Talking Point**: "Secure route protection"

#### **Step 4: Show User Profile Management**

1. **Visit Profile Page**: http://localhost:5000/profile
   - **Show**: User information from Keycloak token
   - **Show**: Claims like name, email, username
   - **Talking Point**: "JWT token-based user data"

2. **Navigate Using Menu**
   - **Show**: Top navigation with user dropdown
   - **Talking Point**: "Responsive, authenticated interface"

#### **Step 5: Test Security Features**

1. **Try Accessing Protected Route Without Login**
   - Open new incognito/private tab
   - Visit: http://localhost:5000/dashboard
   - **Expected**: Redirected to login (demonstrates route protection)
   - **Talking Point**: "Proper security - protected routes require authentication"

2. **Demonstrate Logout Functionality**
   - Back to logged-in tab
   - Click user dropdown → "Logout"
   - **Expected**: Redirected to homepage
   - **Expected**: "Successfully logged out!" message
   - **Expected**: Navigation shows "Login/Register" (not user dropdown)
   - **Talking Point**: "Clean session management"

3. **Test Clean Logout**
   - Try accessing http://localhost:5000/dashboard again
   - **Expected**: Redirected to login (proves session cleared)
   - **Talking Point**: "Complete session cleanup"

#### **Step 6: Multi-User Support Demo**

1. **Login as Different User**
   - Click "Sign In"
   - Use: `testuser` / `testpass123`
   - **Expected**: Clean login as different user
   - **Expected**: Dashboard shows correct user information
   - **Talking Point**: "Multi-user support with no session crossover"

#### **Step 7: Admin Console Demo (Optional)**

1. **Access Keycloak Admin**: http://localhost:8080/admin
   - Login: `admin` / `admin123`

2. **Show User Management**
   - Navigate to "webapp-realm" → "Users"
   - Show the registered users
   - **Talking Point**: "Centralized user management"

3. **Show Client Configuration**
   - Navigate to "Clients" → "webapp-client"
   - Show OAuth 2.0 client settings
   - Explain redirect URIs and scopes
   - **Talking Point**: "Standards-based configuration"

---

## 🎯 Key Demo Points to Emphasize

### 1. **No Custom Registration Forms**
- "We use Keycloak's battle-tested registration UI"
- "No need to maintain custom validation or security"
- "Consistent user experience with login"

### 2. **Standards Compliance**  
- "Full OAuth 2.0 and OpenID Connect compliance"
- "Industry standard security protocols"
- "Easy integration with other services"

### 3. **Scalability & Security**
- "Centralized user management"
- "Built-in security features like brute force protection"
- "Easy to add SSO, social login, MFA"

### 4. **Developer Experience**
- "Simple Docker setup - one command to run"
- "Automated realm configuration"
- "Health checks and monitoring"

---

# 📊 Technical Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Browser  │◄──►│   Flask App     │◄──►│    Keycloak     │
│                 │    │   (Port 5000)   │    │   (Port 8080)   │
│  - Registration │    │                 │    │                 │
│  - Login        │    │ • Route Protection│    │ • User Storage  │
│  - Dashboard    │    │ • Session Mgmt   │    │ • Authentication│
└─────────────────┘    │ • Token Handling │    │ • Authorization │
                       └─────────────────┘    └─────────────────┘
                                 │                       │
                                 │            ┌─────────────────┐
                                 └────────────┤   PostgreSQL    │
                                              │   (Port 5432)   │
                                              │                 │
                                              │ • User Data     │
                                              │ • Sessions      │
                                              │ • Configuration │
                                              └─────────────────┘
```

### **Authentication Flow:**
1. User clicks register/login
2. Flask redirects to Keycloak
3. Keycloak handles authentication
4. Keycloak redirects back with authorization code  
5. Flask exchanges code for access token
6. Flask stores token and user session
7. Protected routes validate token

---

# 📊 Project Structure & File Contributions

## 📁 Project File Organization

```
keycloak/
├── 🐳 docker-compose.yml          # Container orchestration
├── 📜 README.md                   # Complete documentation (this file)
└── web-app/
    ├── 🐍 app.py                  # Main Flask application
    ├── ⚙️ init_realm.py           # Keycloak realm setup script
    ├── 🐳 Dockerfile              # Flask app container config
    ├── 📦 requirements.txt        # Python dependencies
    ├── 🔧 .env.example           # Environment variables template
    ├── 🔧 .env                   # Environment variables (auto-generated)
    └── templates/
        ├── 🎨 base.html           # Common layout template
        ├── 🏠 index.html          # Homepage template
        ├── 📊 dashboard.html      # User dashboard template
        └── 👤 profile.html        # User profile template
```

---

## 🔧 File Contributions & Purpose

### Core Infrastructure

#### `docker-compose.yml` 
**Role**: 🏢 **Infrastructure Orchestrator**
- Defines 3 services: PostgreSQL, Keycloak, Flask web app
- Sets up networking between containers
- Manages data persistence with volumes
- Configures environment variables
- **Key Feature**: One-command deployment (`docker-compose up -d`)

#### `web-app/Dockerfile`
**Role**: 🐳 **Application Container Builder**
- Packages Flask app into Docker container
- Installs Python dependencies
- Sets up working directory and entry point
- **Key Feature**: Containerized deployment for consistency

---

### Authentication & Security

#### `web-app/app.py` (250+ lines)
**Role**: 🔐 **Authentication Controller & Web Server**

**Key Functions**:
```python
# Authentication Flow
@app.route('/login')           # Initiates OAuth 2.0 flow
@app.route('/callback')        # Handles OAuth callback
@app.route('/logout')          # Clears user session

# Registration (IMPROVED APPROACH)
@app.route('/register')        # Redirects to Keycloak's built-in UI
@app.route('/registration-success')  # Handles post-registration

# Protected Routes
@app.route('/dashboard')       # User dashboard (login required)
@app.route('/profile')         # User profile (login required)

# Utilities
@app.route('/health')          # Health check endpoint
login_required()               # Route protection decorator
get_user_info()               # Extract user data from tokens
```

**Security Features Implemented**:
- ✅ OAuth 2.0 Authorization Code Flow
- ✅ CSRF protection via Keycloak
- ✅ Secure session management
- ✅ Token-based authentication
- ✅ Route protection with decorators

#### `web-app/init_realm.py`
**Role**: ⚙️ **Keycloak Configuration Automator**

**What it creates**:
```python
# Realm Configuration
realm_data = {
    "registrationAllowed": True,      # 🔑 Enables user registration
    "loginWithEmailAllowed": True,    # Email login support
    "resetPasswordAllowed": True,     # Password reset feature
    "bruteForceProtected": True,      # Security protection
    "defaultRoles": ["user"]          # Default user role
}

# OAuth Client Configuration  
client_data = {
    "clientId": "webapp-client",
    "redirectUris": ["/callback"],    # OAuth redirect endpoints
    "standardFlowEnabled": True,      # Authorization code flow
    "directAccessGrantsEnabled": True # Direct login support
}
```

**Key Achievement**: 🚀 **Zero-config Keycloak setup** - runs automatically on startup

---

### User Interface

#### `web-app/templates/base.html`
**Role**: 🎨 **UI Foundation**
- Bootstrap-based responsive layout
- Navigation menu with dynamic authentication state
- Flash message system for user feedback
- **Registration Link**: `{{ url_for('register') }}` → Routes to Keycloak's UI

#### `web-app/templates/index.html`  
**Role**: 🏠 **Landing Page**
- Welcome page with feature highlights
- Authentication status awareness
- Call-to-action buttons for login/registration
- **Key Feature**: Seamless registration flow integration

#### `web-app/templates/dashboard.html`
**Role**: 📊 **Protected User Area** 
- Displays authenticated user information
- Shows data retrieved from Keycloak tokens
- Demonstrates successful authentication flow

#### `web-app/templates/profile.html`
**Role**: 👤 **User Profile Display**
- Shows detailed user information
- Displays Keycloak user claims (name, email, roles)
- Demonstrates token data extraction

---

### Configuration & Dependencies

#### `web-app/requirements.txt`
**Role**: 📦 **Dependency Manager**
```
Flask==2.3.2                    # Web framework
python-keycloak==3.7.0         # Keycloak integration
python-dotenv==1.0.0           # Environment variables
requests==2.31.0               # HTTP client
```

#### `web-app/.env.example`
**Role**: 🔧 **Configuration Template**
- Environment variable examples
- Keycloak connection settings
- Flask configuration options
- **Security**: No secrets committed to repository

---

## 🏆 Key Implementation Highlights

### 1. **Simplified Registration Flow**
- ❌ **Before**: Custom Flask form with validation, user creation, error handling
- ✅ **Now**: Simple redirect to Keycloak's battle-tested UI
- 💡 **Benefit**: Less code, more security, consistent UX

### 2. **Standards-Based Authentication**
- 🔐 Full OAuth 2.0 & OpenID Connect compliance
- 🎫 JWT token-based authentication
- 🔄 Automatic token refresh capabilities
- 🛡️ CSRF protection built-in

### 3. **Production-Ready Setup**
- 🐳 Docker containerization for easy deployment
- 🔧 Environment-based configuration
- 🏥 Health check endpoints
- 📊 Comprehensive logging

### 4. **Developer Experience**
- 🚀 One command to start everything: `docker-compose up -d`
- ⚙️ Automatic Keycloak realm configuration
- 🔍 Built-in troubleshooting with health checks
- 📜 Comprehensive documentation

---

## 💡 Technical Decisions Made

1. **Used Keycloak's Built-in Registration**: Instead of custom forms
2. **Docker Compose**: For easy multi-service deployment  
3. **Flask Sessions**: For simple token storage
4. **Bootstrap UI**: For responsive, professional appearance
5. **Environment Variables**: For flexible configuration
6. **Health Checks**: For monitoring and troubleshooting

This architecture provides a **secure, scalable, and maintainable** authentication solution using industry standards.

---

# 🧪 Testing & Verification

## ✅ **Current Status: All Issues Fixed**

### **Issues That Were Resolved:**

#### Issue 1: Registration Flow ✅ FIXED
- **Before**: Users were automatically logged in after registration
- **After**: Users are redirected to login page with success message

#### Issue 2: Logout Session Persistence ✅ FIXED  
- **Before**: Keycloak sessions persisted after logout, causing auto-login
- **After**: Complete session cleanup on both Flask and Keycloak sides

---

## 🧪 **Testing the Application**

### **Important: Use Clean Browser State**
**Before testing, use an incognito/private browser window** to avoid cached Keycloak sessions.

### **Test 1: Registration Flow**

1. **Visit the app**: http://localhost:5000
2. **Click "Create Account"**
   - Should redirect to: `http://localhost:8080/realms/webapp-realm/protocol/openid-connect/registrations`
3. **Fill registration form** (use new details):
   ```
   First Name: Test
   Last Name: Demo
   Username: testdemo2
   Email: testdemo2@example.com
   Password: TestDemo123!
   ```
4. **Submit registration**
   - **Expected**: Redirect back to Flask app with success message
   - **Expected**: Should be on login page, NOT logged in automatically
   - **Expected**: Message: "Registration successful! Please log in with your new account."

### **Test 2: Login with New User**

1. **Click "Sign In"**
2. **Use the credentials from registration**
3. **Expected**: Successfully logs in and shows dashboard
4. **Expected**: No issues, clean login process

### **Test 3: Logout Functionality**  

1. **While logged in, click user dropdown → "Logout"**
2. **Expected**: Redirected to homepage (http://localhost:5000)
3. **Expected**: See "Successfully logged out!" message
4. **Expected**: Navigation shows "Login" and "Register" buttons (not user dropdown)

### **Test 4: Verify Clean Logout**  

1. **Try accessing protected page**: http://localhost:5000/dashboard
2. **Expected**: Redirected to login (proves session is cleared)

### **Test 5: Multi-User Support**

1. **After logout, click "Sign In"**
2. **Try logging in as a different user** (e.g., `testuser` / `testpass123`)
3. **Expected**: Should login as the new user, not auto-login as previous user
4. **Expected**: Dashboard shows correct user information

---

## 🚫 **Fixed Logout Implementation**

### **Logout Technical Details:**

```python
@app.route('/logout')
def logout():
    refresh_token = session.get('refresh_token')
    
    # 1. Logout from Keycloak
    if refresh_token:
        keycloak_openid.logout(refresh_token)
    
    # 2. Clear Flask session  
    session.clear()
    
    # 3. Redirect with success message
    flash('Successfully logged out!', 'info')
    return redirect(url_for('index'))
```

### **Why This Works:**
- ✅ `keycloak_openid.logout()` ends the Keycloak session
- ✅ `session.clear()` removes Flask session data
- ✅ Simple redirect avoids complex URL redirections
- ✅ Flash message provides user feedback

### **New Routes Added:**
- `/registration-success` - Handles post-registration redirect
- Updated `/register` - Now redirects to registration-success instead of callback
- Updated `/logout` - Now performs complete Keycloak logout

---

# 🔧 Troubleshooting

## ⚠️ **Common Issues & Solutions**

### **Services Not Starting:**
```bash
# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Restart services
docker-compose restart

# Clean restart (removes data)
docker-compose down -v
docker-compose up -d --build
```

### **Registration Still Auto-Logs In:**
1. Clear browser cookies for localhost:8080
2. Use incognito/private browsing
3. Check that client configuration has new redirect URIs

### **Logout Doesn't Work Properly:**
1. Check browser developer tools for redirect loops
2. Ensure both Flask session and Keycloak session are cleared
3. Restart web-app: `docker-compose restart web-app`

### **Keycloak Not Accessible:**
- Wait 60+ seconds for Keycloak to fully initialize
- Check logs: `docker-compose logs keycloak`
- Verify health: http://localhost:5000/health

### **Authentication Fails:**
- Verify client secret matches in Docker Compose and Keycloak
- Check redirect URIs are correctly configured
- Ensure Keycloak is accessible at http://localhost:8080

### **Demo Fails:**
1. Restart services: `docker-compose restart web-app`
2. Clear browser state completely
3. Use fresh incognito window for each demo run

---

## 📊 **Health Check & Monitoring**

```bash
# Check all services status
docker-compose ps

# View application health
curl http://localhost:5000/health
# Should return: {"status": "healthy", "openid_connection": "connected"}

# View specific service logs
docker-compose logs -f keycloak
docker-compose logs -f web-app
docker-compose logs -f postgres

# Restart a specific service
docker-compose restart web-app
```

# 🚀 Next Steps / Extensions

1. **Add Social Login** (Google, GitHub)
2. **Implement Multi-Factor Authentication**
3. **Add Role-Based Access Control**
4. **Custom Keycloak Themes**
5. **API Authentication for microservices**
6. **Production deployment with HTTPS**

---

# 📚 Additional Resources

- [Keycloak Documentation](https://www.keycloak.org/documentation)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [OAuth 2.0 Specification](https://tools.ietf.org/html/rfc6749)
- [OpenID Connect](https://openid.net/connect/)

---

# 🎆 **Ready for Demo!**

Your application now demonstrates:
- ✅ **Professional registration flow** (redirects to login after registration)
- ✅ **Clean logout behavior** (proper session termination)
- ✅ **Multi-user support** (no session crossover between users)  
- ✅ **Security best practices** (explicit login required after logout)
- ✅ **Standards compliance** (OAuth 2.0 & OpenID Connect)
- ✅ **Production-ready architecture** (Docker, health checks, logging)

## 📺 **Start Your Demo Now:**

```bash
# 1. Start the application
docker-compose up -d --build

# 2. Wait 60 seconds, then open:
# http://localhost:5000

# 3. Use incognito/private browser for clean demo
```

**Perfect for presentations! The registration flow will demonstrate how modern applications delegate authentication to specialized identity providers instead of building custom solutions.** 🎉

---

## 🏁 **Project Complete**

This Keycloak web application showcases:
- **Enterprise-grade authentication** using industry standards
- **Clean, maintainable code** with proper separation of concerns
- **Professional user experience** with intuitive flows
- **Scalable architecture** ready for production deployment

**Built with ❤️ using Flask + Keycloak + Docker**
