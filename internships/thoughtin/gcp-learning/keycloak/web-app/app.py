from flask import Flask, request, redirect, url_for, session, render_template, flash, jsonify, render_template_string
from keycloak import KeycloakOpenID, KeycloakAdmin, KeycloakGetError
import os
import time
import logging
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'change-this')

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Keycloak configuration
# Internal URL for container-to-container communication
KEYCLOAK_SERVER_URL = os.environ.get('KEYCLOAK_SERVER_URL', 'http://localhost:8080')
# External URL for browser redirection (what users will access)
KEYCLOAK_EXTERNAL_URL = os.environ.get('KEYCLOAK_EXTERNAL_URL', 'http://localhost:8080')
KEYCLOAK_REALM = os.environ.get('KEYCLOAK_REALM', 'webapp-realm')
KEYCLOAK_CLIENT_ID = os.environ.get('KEYCLOAK_CLIENT_ID', 'webapp-client')
KEYCLOAK_CLIENT_SECRET = os.environ.get('KEYCLOAK_CLIENT_SECRET', 'webapp-client-secret-2024')
KEYCLOAK_ADMIN_USERNAME = os.environ.get('KEYCLOAK_ADMIN_USERNAME', 'admin')
KEYCLOAK_ADMIN_PASSWORD = os.environ.get('KEYCLOAK_ADMIN_PASSWORD', 'admin123')

# Initialize Keycloak OpenID client
keycloak_openid = KeycloakOpenID(
    server_url=KEYCLOAK_SERVER_URL,
    client_id=KEYCLOAK_CLIENT_ID,
    realm_name=KEYCLOAK_REALM,
    client_secret_key=KEYCLOAK_CLIENT_SECRET
)

# Initialize Keycloak Admin client with error handling
def get_admin_client():
    # This function allows us to lazily initialize the admin client
    # and handle errors gracefully
    try:
        # Wait a bit for Keycloak to be fully ready
        import time
        time.sleep(1)
        
        admin_client = KeycloakAdmin(
            server_url=KEYCLOAK_SERVER_URL,
            username=KEYCLOAK_ADMIN_USERNAME,
            password=KEYCLOAK_ADMIN_PASSWORD,
            realm_name='master',  # Admin authenticates against master realm
            user_realm_name=KEYCLOAK_REALM,  # But performs operations on webapp-realm
            client_id='admin-cli',
            verify=True
        )
        
        # Test the connection by getting realm info
        try:
            admin_client.get_realm(KEYCLOAK_REALM)
            logger.info("Successfully connected to Keycloak admin")
            return admin_client
        except Exception as test_e:
            logger.error(f"Admin client connection test failed: {test_e}")
            return None
            
    except Exception as e:
        logger.error(f"Failed to initialize Keycloak admin client: {e}")
        return None

# Initialize admin client on first use, not at startup
keycloak_admin = None

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'access_token' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_user_info():
    if 'access_token' not in session:
        return None
    try:
        return keycloak_openid.userinfo(session['access_token'])
    except:
        return None

@app.route('/')
def index():
    """Home page"""
    user_info = get_user_info()
    return render_template('index.html', user_info=user_info)

@app.route('/login')
def login():
    if 'access_token' in session:
        return redirect(url_for('dashboard'))
    
    try:
        # Use the internal server URL to get auth endpoint, then replace with external URL
        auth_url = keycloak_openid.auth_url(
            redirect_uri=url_for('callback', _external=True),
            scope="openid email profile"
        )
        
        # Replace internal server URL with external URL for browser redirect
        if KEYCLOAK_SERVER_URL != KEYCLOAK_EXTERNAL_URL:
            auth_url = auth_url.replace(KEYCLOAK_SERVER_URL, KEYCLOAK_EXTERNAL_URL)
        
        return redirect(auth_url)
    except Exception as e:
        logger.error(f"Login failed: {e}")
        flash('Unable to connect to authentication server. Please try again later.', 'error')
        return redirect(url_for('index'))

@app.route('/callback')
def callback():
    if 'error' in request.args:
        flash('Authentication failed', 'error')
        return redirect(url_for('index'))
    
    if 'code' not in request.args:
        flash('Authorization code not found', 'error')
        return redirect(url_for('index'))
    
    try:
        token = keycloak_openid.token(
            grant_type='authorization_code',
            code=request.args['code'],
            redirect_uri=url_for('callback', _external=True)
        )
        
        session['access_token'] = token['access_token']
        session['refresh_token'] = token.get('refresh_token')
        
        flash('Successfully logged in!', 'success')
        return redirect(url_for('dashboard'))
        
    except Exception:
        flash('Authentication failed. Please try again.', 'error')
        return redirect(url_for('index'))

@app.route('/logout')
def logout():
    """Logout user and clear both Flask session and Keycloak session"""
    try:
        # Get the refresh token for Keycloak logout
        refresh_token = session.get('refresh_token')
        
        # Try to logout from Keycloak first
        if refresh_token:
            try:
                keycloak_openid.logout(refresh_token)
                logger.info("Successfully logged out from Keycloak")
            except Exception as e:
                logger.warning(f"Could not logout from Keycloak: {e}")
        
        # Clear Flask session
        session.clear()
        
        # Set success message
        flash('Successfully logged out!', 'info')
        
        # Redirect to home page
        return redirect(url_for('index'))
        
    except Exception as e:
        logger.error(f"Logout error: {e}")
        session.clear()  # Ensure session is cleared even if there's an error
        flash('Logged out!', 'info')
        return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    user_info = get_user_info()
    return render_template('dashboard.html', user_info=user_info)

@app.route('/profile')
@login_required
def profile():
    """User profile page"""
    user_info = get_user_info()
    return render_template('profile.html', user_info=user_info)

@app.route('/register')
def register():
    """Redirect to Keycloak's built-in registration page"""
    try:
        # Build the Keycloak registration URL that redirects to login after registration
        registration_url = f"{KEYCLOAK_EXTERNAL_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/registrations"
        registration_url += f"?client_id={KEYCLOAK_CLIENT_ID}"
        registration_url += f"&response_type=code"
        registration_url += f"&redirect_uri={url_for('registration_success', _external=True)}"
        registration_url += f"&scope=openid email profile"
        
        return redirect(registration_url)
    except Exception as e:
        logger.error(f"Registration redirect failed: {e}")
        flash('Unable to access registration page. Please try again later.', 'error')
        return redirect(url_for('index'))

@app.route('/registration-success')
def registration_success():
    """Handle successful registration and redirect to login"""
    # Clear any existing session to ensure clean login
    session.clear()
    
    # Check if we got an authorization code (user completed registration)
    if 'code' in request.args:
        flash('Registration successful! Please log in with your new account.', 'success')
    else:
        flash('Registration completed. Please log in with your new account.', 'info')
    
    return redirect(url_for('login'))

@app.route('/api/user')
@login_required
def api_user():
    """API endpoint to get current user information"""
    user_info = get_user_info()
    return jsonify(user_info)

@app.route('/health')
def health():
    """Health check endpoint"""
    try:
        # Test OpenID connection
        openid_status = 'unknown'
        try:
            well_known = keycloak_openid.well_known()
            openid_status = 'connected' if well_known else 'failed'
        except Exception as e:
            openid_status = f'failed: {str(e)[:100]}'
        
        # Test admin connection
        admin_status = 'unknown'
        try:
            admin_client = get_admin_client()
            admin_status = 'connected' if admin_client else 'failed'
        except Exception as e:
            admin_status = f'failed: {str(e)[:100]}'
        
        return jsonify({
            'status': 'healthy',
            'keycloak_server': KEYCLOAK_SERVER_URL,
            'keycloak_external': KEYCLOAK_EXTERNAL_URL,
            'realm': KEYCLOAK_REALM,
            'client_id': KEYCLOAK_CLIENT_ID,
            'openid_connection': openid_status,
            'admin_connection': admin_status
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e),
            'keycloak_server': KEYCLOAK_SERVER_URL,
            'realm': KEYCLOAK_REALM
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
