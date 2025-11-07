#!/usr/bin/env python3
# file: buzzheavier/generator.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Date: 2025-10-21 21:53:58.265996
# Description: Buzzheavier Link Download Generator
# License: MIT

import os
import sys

from richcolorlog import setup_logging
logger = setup_logging()

from parserheader import ParserHeader
from progress_session import ProgressSession
import re
from urllib.parse import urlparse

# if not os.getenv('LOGGING') and not os.getenv('NOT_LOGGING'):
# os.environ.update({'NO_LOGGING':'1'})

class Generator:
    def __init__(self, url=None, cookies={}, download_path = os.getcwd()):
        self.sess = ProgressSession()
        logger.debug(f"self.sess: {self.sess}")
        self.cookies = cookies
        self.url = url
        self.download_path = download_path
    
    def set_headers(self, url):
        """Set headers untuk request ke Buzzheavier"""
        self.headers_str = f"""
user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36
sec-ch-ua: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
hx-current-url: {url}
sec-ch-ua-mobile: ?0
hx-request: true
accept: */*
sec-fetch-site: same-origin
sec-fetch-mode: cors
sec-fetch-dest: empty
referer: {url}
accept-language: en-US,en;q=0.9
priority: u=1, i
accept-encoding: gzip, br"""
        
        logger.info(f"headers = {self.headers_str}", lexer='json')
        self.headers = ParserHeader(self.headers_str)()
        return self.headers
    
    def extract_file_id(self, url):
        """
        Extract file ID from various URL formats:
        - https://buzzheavier.com/k4kbem6pepf9/
        - https://buzzheavier.com/k4kbem6pepf9/download
        - k4kbem6pepf9
        """
        # Remove trailing slash
        url = url.rstrip('/')
        
        # If it's just a file ID (no http/https)
        if not url.startswith(('http://', 'https://')):
            # Clean any slashes
            file_id = url.strip('/').split('/')
            if file_id:
                file_id = file_id[len(file_id) - 1] #cython ready
                return file_id
            return None
        
        # Parse URL
        parsed = urlparse(url)
        path = parsed.path.strip('/')
        
        # Remove /download if present
        if path.endswith('/download'):
            # path = path[:-9]  # Remove '/download'
            path = path[len(path) - 9] #cython ready
        
        # Get the file ID (last part of path)
        parts = [p for p in path.split('/') if p.strip()]
        if parts:
            # file_id = parts[-1]
            file_id = parts[len(parts) - 1] #cython ready
            logger.info(f"📋 Extracted file_id: {file_id}")
            return file_id
        
        return None
    
    def build_download_url(self, url):
        """
        Build proper download URL from various input formats
        Returns: (download_url, base_url)
        """
        # Extract file ID
        file_id = self.extract_file_id(url)
        
        if not file_id:
            logger.error("❌ Could not extract file ID from URL!")
            return None, None
        
        # Build URLs
        base_url = f"https://buzzheavier.com/{file_id}"
        download_url = f"{base_url}/download"
        
        logger.info(f"🔗 Base URL: {base_url}")
        logger.info(f"📥 Download URL: {download_url}")
        
        return download_url, base_url
    
    def generator(self, url=None, headers=None, cookies=None, download_it = False):
        """
        Generate direct download link from Buzzheavier URL
        
        Args:
            url: Buzzheavier URL or file ID
            headers: Optional custom headers
            cookies: Optional cookies
            
        Returns:
            Direct download URL or False if failed
        """
        # Use provided URL or stored URL
        url = url or self.url
        logger.info(f"url: {url}")  
        logger.info(f"headers: {headers}")  
        logger.info(f"cookies: {cookies}")  
        logger.info(f"download_it: {download_it}")  

        if not url:
            logger.error("❌ No URL provided!")
            return False
        
        # Build proper download URL
        download_url, base_url = self.build_download_url(url)
        
        if not download_url:
            return False
        
        # Set headers (use base_url for referer)
        headers = headers or self.set_headers(base_url)
        logger.info(f"📨 Headers: {headers}")
        
        if headers:
            self.sess.headers.update(headers)
        
        # Set cookies
        cookies = cookies or self.cookies
        logger.info(f"🍪 Cookies: {cookies}")
        
        if cookies:
            self.sess.cookies.update(cookies)
        
        try:
            # Make request to download URL
            logger.info(f"🚀 Requesting: {download_url}")
            response = self.sess.get(download_url, allow_redirects=False, timeout=30)
            
            logger.debug(f"📊 Status Code: {response.status_code}")
            logger.debug(f"📋 Response Headers: {dict(response.headers)}")
            
            # Get redirect URL from hx-redirect header
            direct_url = response.headers.get('hx-redirect') or response.headers.get('Hx-Redirect')
            
            if direct_url:
                # If redirect URL is relative, make it absolute
                if direct_url.startswith('/'):
                    direct_url = f"https://buzzheavier.com{direct_url}"
                
                logger.info(f"✅ Direct URL: {direct_url}")
                return direct_url
            else:
                # Try to get from Location header
                location = response.headers.get('Location') or response.headers.get('location')
                if location:
                    logger.info(f"✅ Direct URL (from Location): {location}")
                    return location
                
                logger.error(f"❌ No redirect URL found in headers!")
                logger.debug(f"Available headers: {list(response.headers.keys())}")
                return False
                
        except Exception as e:
            logger.error(f"❌ Error during request: {str(e)}")
            return False


# Usage examples
if __name__ == '__main__':
    os.environ.update({'LOGGING':'1'})
    # Test cases
    if len(sys.argv) > 1:
        test_urls = sys.argv[1:]
    else:
        test_urls = [
            "https://buzzheavier.com/k4kbem6pepf9",
            "https://buzzheavier.com/k4kbem6pepf9/download",
            "https://buzzheavier.com/k4kbem6pepf9",
            "k4kbem6pepf9",
        ]
    logger.info(f"test_urls: {test_urls}")
    
    print("🧪 Testing Buzzheavier Generator\n")
    print("=" * 60)
    
    for url in test_urls:
        print(f"\n📝 Testing: {url}")
        gen = Generator(url)
        result = gen.generator()
        
        if result and not 'notfound' in result:
            print(f"✅ Success: {result}")
        elif 'notfound' in result:
            print(f"❌ Failed: link has expired !")
        else:
            print(f"❌ Failed to generate link")
        
        print("-" * 60)