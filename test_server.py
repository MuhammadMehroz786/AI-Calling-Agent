#!/usr/bin/env python3

import requests
import sys

def test_server():
    urls_to_test = [
        'http://localhost:8080',
        'http://127.0.0.1:8080',
        'http://0.0.0.0:8080'
    ]
    
    print("Testing Flask server accessibility...")
    print("=" * 50)
    
    for url in urls_to_test:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✅ SUCCESS: {url} - Status: {response.status_code}")
                print(f"   Server is accessible!")
                return True
            else:
                print(f"❌ ERROR: {url} - Status: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"❌ CONNECTION ERROR: Cannot connect to {url}")
        except requests.exceptions.Timeout:
            print(f"❌ TIMEOUT: {url} took too long to respond")
        except Exception as e:
            print(f"❌ ERROR: {url} - {str(e)}")
    
    print("\n" + "=" * 50)
    print("If all tests failed, the server might not be running.")
    print("Try running: python3 app.py")
    return False

if __name__ == "__main__":
    test_server()