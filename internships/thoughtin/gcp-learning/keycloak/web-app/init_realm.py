#!/usr/bin/env python3
"""
Keycloak realm initialization script.
This script will set up the webapp-realm with all necessary configurations.
"""

import os
import time
import json
import requests
import logging
from keycloak import KeycloakAdmin, KeycloakGetError

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
KEYCLOAK_SERVER_URL = os.environ.get('KEYCLOAK_SERVER_URL', 'http://keycloak:8080')
KEYCLOAK_ADMIN_USERNAME = os.environ.get('KEYCLOAK_ADMIN_USERNAME', 'admin')
KEYCLOAK_ADMIN_PASSWORD = os.environ.get('KEYCLOAK_ADMIN_PASSWORD', 'admin123')
REALM_NAME = 'webapp-realm'
CLIENT_ID = 'webapp-client'
CLIENT_SECRET = 'webapp-client-secret-2024'

def wait_for_keycloak(max_attempts=30):
    """Wait for Keycloak to be ready"""
    for attempt in range(max_attempts):
        try:
            response = requests.get(f"{KEYCLOAK_SERVER_URL}/realms/master", timeout=5)
            if response.status_code == 200:
                logger.info("Keycloak is ready!")
                return True
        except requests.RequestException:
            pass
        
        logger.info(f"Waiting for Keycloak... (attempt {attempt + 1}/{max_attempts})")
        time.sleep(5)
    
    logger.error("Keycloak did not become ready in time")
    return False

def create_realm_and_client():
    """Create the webapp realm and client if they don't exist"""
    try:
        # Initialize admin client
        admin = KeycloakAdmin(
            server_url=KEYCLOAK_SERVER_URL,
            username=KEYCLOAK_ADMIN_USERNAME,
            password=KEYCLOAK_ADMIN_PASSWORD,
            realm_name='master',
            verify=True
        )
        
        # Check if realm exists
        try:
            admin.get_realm(REALM_NAME)
            logger.info(f"Realm '{REALM_NAME}' already exists")
        except KeycloakGetError:
            # Create realm
            logger.info(f"Creating realm '{REALM_NAME}'...")
            realm_data = {
                "id": REALM_NAME,
                "realm": REALM_NAME,
                "displayName": "Web App Realm",
                "enabled": True,
                "registrationAllowed": True,
                "loginWithEmailAllowed": True,
                "duplicateEmailsAllowed": False,
                "resetPasswordAllowed": True,
                "editUsernameAllowed": False,
                "bruteForceProtected": True,
                "roles": {
                    "realm": [
                        {
                            "name": "user",
                            "description": "User role",
                            "composite": False
                        }
                    ]
                },
                "defaultRoles": ["user"]
            }
            admin.create_realm(realm_data)
            logger.info(f"Realm '{REALM_NAME}' created successfully")
        
        # Switch to the webapp realm
        admin.realm_name = REALM_NAME
        
        # Check if client exists
        clients = admin.get_clients()
        client_exists = any(client['clientId'] == CLIENT_ID for client in clients)
        
        if not client_exists:
            logger.info(f"Creating client '{CLIENT_ID}'...")
            client_data = {
                "clientId": CLIENT_ID,
                "name": "Python Web Application Client",
                "enabled": True,
                "clientAuthenticatorType": "client-secret",
                "secret": CLIENT_SECRET,
                "redirectUris": [
                    "http://localhost:5000/callback",
                    "http://localhost:5000/auth/callback",
                    "http://localhost:5000/registration-success",
                    "http://localhost:5000/logout-success"
                ],
                "webOrigins": ["http://localhost:5000"],
                "standardFlowEnabled": True,
                "implicitFlowEnabled": False,
                "directAccessGrantsEnabled": True,
                "serviceAccountsEnabled": False,
                "publicClient": False,
                "protocol": "openid-connect",
                "fullScopeAllowed": True,
                "defaultClientScopes": [
                    "web-origins",
                    "role_list",
                    "profile",
                    "roles",
                    "email"
                ]
            }
            admin.create_client(client_data)
            logger.info(f"Client '{CLIENT_ID}' created successfully")
        else:
            logger.info(f"Client '{CLIENT_ID}' already exists")
        
        # Create test user if it doesn't exist
        try:
            admin.get_user_id("testuser")
            logger.info("Test user already exists")
        except KeycloakGetError:
            logger.info("Creating test user...")
            test_user = {
                "username": "testuser",
                "enabled": True,
                "firstName": "Test",
                "lastName": "User",
                "email": "test@example.com",
                "emailVerified": True,
                "credentials": [{
                    "type": "password",
                    "value": "testpass123",
                    "temporary": False
                }]
            }
            user_id = admin.create_user(test_user)
            
            # Assign user role
            try:
                user_role = admin.get_realm_role("user")
                admin.assign_realm_roles(user_id, [user_role])
                logger.info("Test user created and role assigned")
            except Exception as e:
                logger.warning(f"Failed to assign role to test user: {e}")
        
        return True
        
    except Exception as e:
        logger.error(f"Failed to set up realm: {e}")
        return False

def main():
    """Main initialization function"""
    logger.info("Starting Keycloak realm initialization...")
    
    # Wait for Keycloak to be ready
    if not wait_for_keycloak():
        logger.error("Keycloak is not ready. Exiting.")
        return False
    
    # Set up realm and client
    if create_realm_and_client():
        logger.info("Realm initialization completed successfully!")
        return True
    else:
        logger.error("Realm initialization failed!")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
