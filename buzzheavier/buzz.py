#!/usr/bin/env python

# author: Hadi Cahyadi (cumulus13@gmail.com)
# purpose: buzzheavier link generator and API client

import sys
# import ctraceback
# sys.excepthook = ctraceback.CTraceback
import requests
from bs4 import BeautifulSoup as bs
import argparse
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeRemainingColumn
from rich.table import Table
from rich.panel import Panel
console = Console()
from configset import configset
from pathlib import Path
from parserheader import Parserheader
from pydebugger.debug import debug
import shutil
import clipboard
from urllib.parse import urlparse
import json
import base64
import os
import traceback
from richcolorlog import setup_logging
try:
    from licface import CustomRichHelpFormatter
except:
    CustomRichHelpFormatter = argparse.RawDescriptionHelpFormatter

logger = setup_logging(exceptions=['urllib'])

os.environ.update({'NO_LOGGING':'1'})

# Import Generator (will use compiled .pyd/.so if available)
try:
    from buzzheavier.generator import Generator
    GENERATOR_AVAILABLE = True
except ImportError:
    GENERATOR_AVAILABLE = False
    console.print("[yellow]⚠️  Generator module not available[/]")

class Buzz:
    CONFIGFILE = Path(__file__).parent / 'buzz.ini'
    CONFIG = configset(str(CONFIGFILE))
    SESS = requests.Session()
    SESS.headers.update(Parserheader()())
    
    # Emoji constants
    EMOJI = {
        'success': '✅',
        'error': '❌',
        'warning': '⚠️',
        'info': 'ℹ️',
        'upload': '📤',
        'download': '📥',
        'folder': '📁',
        'file': '📄',
        'link': '🔗',
        'search': '🔍',
        'config': '⚙️',
        'rocket': '🚀',
        'clock': '⏰',
        'check': '✓',
    }

    @classmethod
    def _get_auth_header(cls):
        """Get authorization header from config"""
        account_id = cls.CONFIG.get_config('buzzheavier', 'account_id')
        if account_id:
            return {'Authorization': f'Bearer {account_id}'}
        return {}

    @classmethod
    def _print_success(cls, message):
        """Print success message with emoji and color"""
        console.print(f"{cls.EMOJI['success']} [bold green]{message}[/]")

    @classmethod
    def _print_error(cls, message):
        """Print error message with emoji and color"""
        console.print(f"{cls.EMOJI['error']} [bold red]{message}[/]")

    @classmethod
    def _print_info(cls, message):
        """Print info message with emoji and color"""
        console.print(f"{cls.EMOJI['info']} [bold cyan]{message}[/]")

    @classmethod
    def _print_warning(cls, message):
        """Print warning message with emoji and color"""
        console.print(f"{cls.EMOJI['warning']} [bold yellow]{message}[/]")

    @classmethod
    def get_name(cls, url):
        """Get file name from buzzheavier URL"""
        try:
            if '/download' in url: 
                url = url.split('/download')[0]
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task(f"{cls.EMOJI['search']} Fetching file info...", total=None)
                a = cls.SESS.get(url, timeout=30)
                content = a.content
                b = bs(content, 'lxml')
                name = b.find('span', {'class':'text-2xl'})
                progress.update(task, completed=True)
                
            debug(name=name)
            if name:
                return name.text
        except Exception as e:
            cls._print_error(f"Error getting name: {str(e)}")
        return ''

    @classmethod
    def generate(cls, url):
        """
        Generate direct download link from buzzheavier URL
        @return: tuple(direct_url: str, name: str, error: bool)
        """
        url = url.strip()
        
        # if debug:
        #     os.environ.update({"NO_LOGGING":"0"})
        #     os.environ.pop("NO_LOGGING")

        logger.info(f"GENERATOR_AVAILABLE: {GENERATOR_AVAILABLE}")
        try:
            # Use compiled Generator if available
            if GENERATOR_AVAILABLE:
                cls._print_info(f"{cls.EMOJI['rocket']} Using optimized generator")
                gen = Generator(url)
                logger.debug(f"gen: {gen}")
                direct_url = gen.generator()
                logger.notice(f"direct_url: {direct_url}")
                
                if direct_url and not 'notfound' in direct_url:
                    print(f"✅ Generated Success")
                    # Get file name
                    p_url = urlparse(url)
                    base_url = f"{p_url.scheme}://{p_url.netloc}{p_url.path.rstrip('/download')}"
                    logger.debug(f"base_url: {base_url}")
                    name = cls.get_name(base_url)
                    logger.debug(f"name: {name}")

                    return direct_url, name, False
                elif 'notfound' in direct_url:
                    # cls._print_error("Failed link has expired !")
                    return "", "", "Failed link has expired !"
                else:
                    # cls._print_error("Failed to generate link")
                    return "", "", "failed to generate link"
            
            # Fallback to original method
            # Clean and prepare URL
            if not "/download" in url:
                url += "/download"
            
            t_url = url.split("//")
            debug(t_url=t_url)
            if len(t_url) > 2: 
                url = "//".join([t_url[0], "/".join(t_url[1:])])
            url = url.strip()
            debug(url=url)
            
            # Update headers
            base_url = url.split("/download")[0]
            logger.debug(f'base_url: {base_url}')
            cls.SESS.headers.update({
                'referer': base_url,
                'hx-current-url': base_url,
                'hx-request': 'true',
                'priority': 'u=1, i'
            })
            debug(self_SESS_headers=cls.SESS.headers)
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TimeRemainingColumn(),
                console=console
            ) as progress:
                task = progress.add_task(f"{cls.EMOJI['download']} Generating direct link...", total=100)
                
                # Make request
                progress.update(task, advance=30)
                a = cls.SESS.get(url.strip(), timeout=30)
                headers = a.headers
                debug(headers=headers)
                
                progress.update(task, advance=30)
                d_url = headers.get('Hx-Redirect')
                logger.info(f"d_url: {d_url}")
                
                if not d_url:
                    progress.update(task, advance=40)
                    return "", "", True
                
                progress.update(task, advance=20)
                name = cls.get_name(base_url)
                progress.update(task, advance=20)
            
            logger.notice(f"d_url: {d_url}")
            logger.notice(f"name: {name}")

            return d_url, name, False
            
        except Exception as e:
            traceback.print_exc()
            cls._print_error(f"Error generating link: {str(e)}")
            logger.error(f"Error generating link: {str(e)}")
            debug(error=str(e))
            return "", "", True

    # ============== API METHODS ==============
    
    @classmethod
    def get_locations(cls):
        """Get available storage locations"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/locations"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['search']} Fetching locations...", total=None)
                headers = cls._get_auth_header()
                response = cls.SESS.get(url, headers=headers, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                locations = response.json()
                cls._print_success("Locations retrieved successfully")
                
                table = Table(title=f"{cls.EMOJI['folder']} Storage Locations")
                table.add_column("ID", style="cyan")
                table.add_column("Name", style="green")
                table.add_column("Status", style="yellow")
                
                for loc in locations:
                    table.add_row(
                        str(loc.get('id', 'N/A')),
                        str(loc.get('name', 'N/A')),
                        str(loc.get('status', 'N/A'))
                    )
                
                console.print(table)
                return locations
            else:
                cls._print_error(f"Failed to get locations: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error getting locations: {str(e)}")
            return None

    @classmethod
    def get_account(cls):
        """Get account information"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/account"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['search']} Fetching account info...", total=None)
                headers = cls._get_auth_header()
                response = cls.SESS.get(url, headers=headers, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                account = response.json()
                cls._print_success("Account info retrieved successfully")
                
                panel_content = f"""[cyan]Account ID:[/] [yellow]{account.get('id', 'N/A')}[/]
[cyan]Email:[/] [yellow]{account.get('email', 'N/A')}[/]
[cyan]Storage Used:[/] [yellow]{account.get('storageUsed', 'N/A')}[/]
[cyan]Storage Limit:[/] [yellow]{account.get('storageLimit', 'N/A')}[/]"""
                
                console.print(Panel(panel_content, title=f"{cls.EMOJI['info']} Account Information", border_style="green"))
                return account
            else:
                cls._print_error(f"Failed to get account: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error getting account: {str(e)}")
            return None

    @classmethod
    def get_root_directory(cls):
        """Get root directory contents"""
        return cls.get_directory(None)

    @classmethod
    def get_directory(cls, directory_id=None):
        """Get directory contents"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs"
            if directory_id:
                url += f"/{directory_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['folder']} Fetching directory...", total=None)
                headers = cls._get_auth_header()
                response = cls.SESS.get(url, headers=headers, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                data = response.json()
                cls._print_success("Directory retrieved successfully")
                
                # Display directories
                if data.get('directories'):
                    table = Table(title=f"{cls.EMOJI['folder']} Directories")
                    table.add_column("ID", style="cyan")
                    table.add_column("Name", style="green")
                    table.add_column("Created", style="yellow")
                    
                    for dir_item in data['directories']:
                        table.add_row(
                            str(dir_item.get('id', 'N/A')),
                            str(dir_item.get('name', 'N/A')),
                            str(dir_item.get('createdAt', 'N/A'))
                        )
                    console.print(table)
                
                # Display files
                if data.get('files'):
                    table = Table(title=f"{cls.EMOJI['file']} Files")
                    table.add_column("ID", style="cyan")
                    table.add_column("Name", style="green")
                    table.add_column("Size", style="yellow")
                    table.add_column("Created", style="magenta")
                    
                    for file_item in data['files']:
                        table.add_row(
                            str(file_item.get('id', 'N/A')),
                            str(file_item.get('name', 'N/A')),
                            str(file_item.get('size', 'N/A')),
                            str(file_item.get('createdAt', 'N/A'))
                        )
                    console.print(table)
                
                return data
            else:
                cls._print_error(f"Failed to get directory: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error getting directory: {str(e)}")
            return None

    @classmethod
    def create_directory(cls, parent_id, name):
        """Create new directory"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{parent_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['folder']} Creating directory...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'name': name}
                response = cls.SESS.post(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code in [200, 201]:
                cls._print_success(f"Directory '{name}' created successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to create directory: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error creating directory: {str(e)}")
            return None

    @classmethod
    def rename_directory(cls, directory_id, new_name):
        """Rename directory"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{directory_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['folder']} Renaming directory...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'name': new_name}
                response = cls.SESS.patch(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                cls._print_success(f"Directory renamed to '{new_name}' successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to rename directory: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error renaming directory: {str(e)}")
            return None

    @classmethod
    def move_directory(cls, directory_id, parent_id):
        """Move directory to new parent"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{directory_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['folder']} Moving directory...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'parentId': parent_id}
                response = cls.SESS.put(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                cls._print_success("Directory moved successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to move directory: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error moving directory: {str(e)}")
            return None

    @classmethod
    def delete_directory(cls, directory_id):
        """Delete directory"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{directory_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['warning']} Deleting directory...", total=None)
                headers = cls._get_auth_header()
                response = cls.SESS.delete(url, headers=headers, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code in [200, 204]:
                cls._print_success("Directory deleted successfully")
                return True
            else:
                cls._print_error(f"Failed to delete directory: {response.status_code}")
                return False
                
        except Exception as e:
            cls._print_error(f"Error deleting directory: {str(e)}")
            return False

    @classmethod
    def rename_file(cls, file_id, new_name):
        """Rename file"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{file_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['file']} Renaming file...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'name': new_name}
                response = cls.SESS.patch(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                cls._print_success(f"File renamed to '{new_name}' successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to rename file: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error renaming file: {str(e)}")
            return None

    @classmethod
    def move_file(cls, file_id, parent_id):
        """Move file to new directory"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{file_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['file']} Moving file...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'parentId': parent_id}
                response = cls.SESS.put(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                cls._print_success("File moved successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to move file: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error moving file: {str(e)}")
            return None

    @classmethod
    def update_file_note(cls, file_id, note):
        """Add or update file note"""
        try:
            api_url = cls.CONFIG.get_config('buzzheavier', 'api_base_url', 'https://buzzheavier.com/api')
            url = f"{api_url}/fs/{file_id}"
            
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
                task = progress.add_task(f"{cls.EMOJI['file']} Updating file note...", total=None)
                headers = cls._get_auth_header()
                headers['Content-Type'] = 'application/json'
                data = {'note': note}
                response = cls.SESS.put(url, headers=headers, json=data, timeout=30)
                progress.update(task, completed=True)
            
            if response.status_code == 200:
                cls._print_success("File note updated successfully")
                return response.json()
            else:
                cls._print_error(f"Failed to update file note: {response.status_code}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error updating file note: {str(e)}")
            return None

    @classmethod
    def upload_file(cls, file_path, parent_id=None, location_id=None, note=None):
        """Upload file to buzzheavier"""
        try:
            if not os.path.exists(file_path):
                cls._print_error(f"File not found: {file_path}")
                return None
            
            file_name = os.path.basename(file_path)
            file_size = os.path.getsize(file_path)
            
            # Build URL
            upload_url = cls.CONFIG.get_config('buzzheavier', 'upload_base_url', 'https://w.buzzheavier.com')
            if parent_id:
                url = f"{upload_url}/{parent_id}/{file_name}"
            else:
                url = f"{upload_url}/{file_name}"
            
            # Add query parameters
            params = []
            if location_id:
                params.append(f"locationId={location_id}")
            if note:
                note_b64 = base64.b64encode(note.encode()).decode()
                params.append(f"note={note_b64}")
            
            if params:
                url += "?" + "&".join(params)
            
            # Prepare headers
            headers = cls._get_auth_header()
            
            # Upload with progress
            with open(file_path, 'rb') as f:
                with Progress(
                    SpinnerColumn(),
                    TextColumn("[progress.description]{task.description}"),
                    BarColumn(),
                    "[progress.percentage]{task.percentage:>3.0f}%",
                    TimeRemainingColumn(),
                    console=console
                ) as progress:
                    task = progress.add_task(f"{cls.EMOJI['upload']} Uploading {file_name}...", total=file_size)
                    
                    def upload_in_chunks():
                        chunk_size = 8192
                        while True:
                            chunk = f.read(chunk_size)
                            if not chunk:
                                break
                            progress.update(task, advance=len(chunk))
                            yield chunk
                    
                    response = cls.SESS.put(url, headers=headers, data=upload_in_chunks(), timeout=300)
            
            if response.status_code in [200, 201]:
                result = response.text
                cls._print_success(f"File uploaded successfully: {file_name}")
                console.print(f"{cls.EMOJI['link']} [cyan]Upload URL:[/] [yellow]{result}[/]")
                return result
            else:
                cls._print_error(f"Failed to upload file: {response.status_code}")
                console.print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            cls._print_error(f"Error uploading file: {str(e)}")
            return None

    @classmethod
    def usage(cls):
        parser = argparse.ArgumentParser(
            description=f"{cls.EMOJI['rocket']} Buzzheavier Link Generator & API Client",
            formatter_class=CustomRichHelpFormatter,
            epilog="""
Examples:
  # Generate direct download link
  buzz https://buzzheavier.com/file/abc123
  
  # Generate link and copy to clipboard
  buzz -c https://buzzheavier.com/file/abc123
  
  # Get account info
  buzz --account
  
  # List root directory
  buzz --list
  
  # Upload file
  buzz --upload myfile.zip
  
  # Upload with note
  buzz --upload myfile.zip --note "Important file"
            """
        )
        
        # Link generation
        parser.add_argument('URL', help='Buzzheavier URL(s) to generate direct links', nargs='*')
        parser.add_argument('-c', '--clip', help='Copy direct link to clipboard', action='store_true')
        
        # API operations
        parser.add_argument('--account', help='Get account information', action='store_true')
        parser.add_argument('--locations', help='Get storage locations', action='store_true')
        parser.add_argument('--list', help='List root directory', action='store_true')
        parser.add_argument('--list-dir', help='List specific directory by ID', metavar='DIR_ID')
        
        # Directory operations
        parser.add_argument('--create-dir', help='Create new directory', metavar='NAME')
        parser.add_argument('--parent-id', help='Parent directory ID for operations', metavar='ID')
        parser.add_argument('--rename-dir', help='Rename directory (requires --dir-id)', metavar='NEW_NAME')
        parser.add_argument('--move-dir', help='Move directory (requires --dir-id and --parent-id)', action='store_true')
        parser.add_argument('--delete-dir', help='Delete directory (requires --dir-id)', action='store_true')
        parser.add_argument('--dir-id', help='Directory ID for operations', metavar='ID')
        
        # File operations
        parser.add_argument('--upload', help='Upload file', metavar='FILE_PATH')
        parser.add_argument('--location-id', help='Storage location ID for upload', metavar='ID')
        parser.add_argument('--note', help='Note for uploaded file', metavar='TEXT')
        parser.add_argument('--rename-file', help='Rename file (requires --file-id)', metavar='NEW_NAME')
        parser.add_argument('--move-file', help='Move file (requires --file-id and --parent-id)', action='store_true')
        parser.add_argument('--update-note', help='Update file note (requires --file-id)', metavar='TEXT')
        parser.add_argument('--file-id', help='File ID for operations', metavar='ID')
        
        # Configuration
        parser.add_argument('--set-account-id', help='Set account ID in config', metavar='ID')
        parser.add_argument('--debug', help = 'Debug mode', action='store_true')
        parser.add_argument('-p', '--download-dir', help = "Save download to directory (url generator) with '-d'")
        
        if len(sys.argv) == 1:
            parser.print_help()
            return
        
        args = parser.parse_args()
        
        # logger.warning(f"os.getenv('NO_LOGGING'): {os.getenv('NO_LOGGING')}")
        # logger.warning(f"os.getenv('LOGGING'): {os.getenv('LOGGING')}")

        if args.debug:
            os.environ.pop("NO_LOGGING")
            os.environ.update({'LOGGING':'1'})

        logger.warning(f"os.getenv('NO_LOGGING'): {os.getenv('NO_LOGGING')}")
        logger.warning(f"os.getenv('LOGGING'): {os.getenv('LOGGING')}")

        # Configuration
        if args.set_account_id:
            cls.CONFIG.write_config('buzzheavier', 'account_id', args.set_account_id)
            cls._print_success(f"Account ID saved to config")
            return
        
        # API operations
        if args.account:
            cls.get_account()
            return
        
        if args.locations:
            cls.get_locations()
            return
        
        if args.list:
            cls.get_root_directory()
            return
        
        if args.list_dir:
            cls.get_directory(args.list_dir)
            return
        
        # Directory operations
        if args.create_dir:
            if not args.parent_id:
                cls._print_error("--parent-id is required for creating directory")
                return
            cls.create_directory(args.parent_id, args.create_dir)
            return
        
        if args.rename_dir:
            if not args.dir_id:
                cls._print_error("--dir-id is required for renaming directory")
                return
            cls.rename_directory(args.dir_id, args.rename_dir)
            return
        
        if args.move_dir:
            if not args.dir_id or not args.parent_id:
                cls._print_error("--dir-id and --parent-id are required for moving directory")
                return
            cls.move_directory(args.dir_id, args.parent_id)
            return
        
        if args.delete_dir:
            if not args.dir_id:
                cls._print_error("--dir-id is required for deleting directory")
                return
            cls.delete_directory(args.dir_id)
            return
        
        # File operations
        if args.upload:
            cls.upload_file(args.upload, args.parent_id, args.location_id, args.note)
            return
        
        if args.rename_file:
            if not args.file_id:
                cls._print_error("--file-id is required for renaming file")
                return
            cls.rename_file(args.file_id, args.rename_file)
            return
        
        if args.move_file:
            if not args.file_id or not args.parent_id:
                cls._print_error("--file-id and --parent-id are required for moving file")
                return
            cls.move_file(args.file_id, args.parent_id)
            return
        
        if args.update_note:
            if not args.file_id:
                cls._print_error("--file-id is required for updating note")
                return
            cls.update_file_note(args.file_id, args.update_note)
            return
        
        # Link generation (default operation)
        if args.URL:
            console.print(Panel(
                f"{cls.EMOJI['rocket']} [bold cyan]Buzzheavier Link Generator[/]",
                border_style="green"
            ))
            
            for url in args.URL:
                console.print(f"\n{cls.EMOJI['link']} [bold]Processing:[/] [cyan]{url}[/]")
                direct_url, name, error = cls.generate(url)
                logger.notice(f"direct_url: {direct_url}")
                logger.alert(f"name: {name}")
                logger.error(f"error: {error}")
                if error:
                    cls._print_error(error)
                    console.print(f"{'─' * shutil.get_terminal_size()[0]}")
                    continue
                
                # Create result panel
                result_text = f"""[cyan]Name:[/]   [yellow]{name}[/]
[cyan]URL:[/]    [green]{direct_url}[/]
[cyan]Status:[/] {cls.EMOJI['success']} [bold green]SUCCESS[/]"""
                
                console.print(Panel(result_text, title=f"{cls.EMOJI['check']} Generated", border_style="green"))
                console.print(f"{'─' * shutil.get_terminal_size()[0]}")
                
                if args.clip:
                    clipboard.copy(direct_url)
                    cls._print_info("Link copied to clipboard!")
            return
        
        # If no arguments, show help
        parser.print_help()


if __name__ == '__main__':
    Buzz.usage()