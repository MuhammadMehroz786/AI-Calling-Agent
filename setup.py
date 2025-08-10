#!/usr/bin/env python3

import os
import sys
import subprocess

def install_dependencies():
    """Install required Python packages"""
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def create_env_file():
    """Create .env file from .env.example if it doesn't exist"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            print("Creating .env file from .env.example...")
            with open('.env.example', 'r') as example:
                with open('.env', 'w') as env:
                    env.write(example.read())
            print("✓ .env file created. Please update it with your actual API keys.")
        else:
            print("Error: .env.example file not found!")
            return False
    else:
        print("✓ .env file already exists.")
    return True

def main():
    print("Setting up Retell AI + Twilio Outbound Calling App...")
    print("=" * 50)
    
    try:
        install_dependencies()
        if create_env_file():
            print("\n" + "=" * 50)
            print("Setup completed successfully!")
            print("\nNext steps:")
            print("1. Update the .env file with your actual API keys:")
            print("   - TWILIO_ACCOUNT_SID")
            print("   - TWILIO_AUTH_TOKEN") 
            print("   - RETELL_API_KEY")
            print("\n2. Run the app with: python app.py")
            print("3. Open http://localhost:5000 in your browser")
            print("\nFor Twilio SIP trunk setup, see the comments in app.py")
    except Exception as e:
        print(f"Error during setup: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()