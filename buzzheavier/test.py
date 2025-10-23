#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# file: buzzheavier/test.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Date: 2025-10-21 19:15:44.603400
# Description: 
# License: MIT

"""
Testing script for Buzzheavier API client
"""

from buzzheavier.buzz import Buzz

def test_link_generation():
    """Test direct link generation"""
    print("=" * 60)
    print("🔗 Testing Link Generation")
    print("=" * 60)
    
    test_url = "https://buzzheavier.com/file/test123"
    direct_url, name, error = Buzz.generate(test_url)
    
    if not error:
        print(f"✅ Success!")
        print(f"Name: {name}")
        print(f"Direct URL: {direct_url}")
    else:
        print(f"❌ Failed to generate link")
    print()

def test_account_info():
    """Test account information retrieval"""
    print("=" * 60)
    print("👤 Testing Account Info")
    print("=" * 60)
    
    account = Buzz.get_account()
    if account:
        print("✅ Account info retrieved successfully")
    else:
        print("❌ Failed to get account info")
        print("💡 Make sure to set your account ID first:")
        print("   buzz --set-account-id YOUR_ACCOUNT_ID")
    print()

def test_locations():
    """Test storage locations retrieval"""
    print("=" * 60)
    print("🌍 Testing Storage Locations")
    print("=" * 60)
    
    locations = Buzz.get_locations()
    if locations:
        print(f"✅ Found {len(locations)} storage location(s)")
    else:
        print("❌ Failed to get locations")
    print()

def test_directory_listing():
    """Test directory listing"""
    print("=" * 60)
    print("📁 Testing Directory Listing")
    print("=" * 60)
    
    contents = Buzz.get_root_directory()
    if contents:
        print("✅ Directory contents retrieved")
        if contents.get('directories'):
            print(f"   Directories: {len(contents['directories'])}")
        if contents.get('files'):
            print(f"   Files: {len(contents['files'])}")
    else:
        print("❌ Failed to list directory")
    print()

def test_file_upload():
    """Test file upload (with a test file)"""
    print("=" * 60)
    print("📤 Testing File Upload")
    print("=" * 60)
    
    # Create a test file
    test_file = "test_upload.txt"
    try:
        with open(test_file, 'w') as f:
            f.write("This is a test file for Buzzheavier upload.\n")
            f.write("Created by test script.\n")
        
        print(f"📝 Created test file: {test_file}")
        
        # Upload the file
        result = Buzz.upload_file(
            test_file,
            note="Test upload from Python script"
        )
        
        if result:
            print("✅ File uploaded successfully")
            print(f"   URL: {result}")
        else:
            print("❌ Failed to upload file")
        
        # Clean up
        import os
        if os.path.exists(test_file):
            os.remove(test_file)
            print(f"🧹 Cleaned up test file")
    except Exception as e:
        print(f"❌ Error during upload test: {str(e)}")
    print()

def main():
    """Run all tests"""
    print("\n" + "🚀" * 30)
    print("BUZZHEAVIER API CLIENT - TEST SUITE")
    print("🚀" * 30 + "\n")
    
    # Test 1: Link Generation (doesn't require auth)
    test_link_generation()
    
    # Test 2: Account Info (requires auth)
    test_account_info()
    
    # Test 3: Storage Locations (requires auth)
    test_locations()
    
    # Test 4: Directory Listing (requires auth)
    test_directory_listing()
    
    # Test 5: File Upload (requires auth)
    # Uncomment to test upload
    # test_file_upload()
    
    print("=" * 60)
    print("✅ Test suite completed!")
    print("=" * 60)
    print("\n💡 Tips:")
    print("   - Set account ID: buzz --set-account-id YOUR_ID")
    print("   - View account: buzz --account")
    print("   - Upload file: buzz --upload myfile.zip")
    print("   - Generate link: buzz https://buzzheavier.com/file/abc123")
    print()

if __name__ == '__main__':
    main()