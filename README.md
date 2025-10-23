# 🚀 Buzzheavier - Link Generator & API Client

Fast and reliable Buzzheavier file hosting service client with direct link generation and full API support.

## ✨ Features

- 🔗 **Direct Link Generation** - Convert Buzzheavier URLs to direct download links
- 📤 **File Upload** - Upload files with progress bar and custom notes
- 📁 **Directory Management** - Create, rename, move, and delete directories
- 📄 **File Management** - Rename, move, and add notes to files
- 🌍 **Storage Locations** - View and select storage locations
- 👤 **Account Info** - View account details and storage usage
- 🎨 **Rich UI** - Beautiful CLI with emojis, colors, and progress bars
- 📋 **Clipboard Support** - Auto-copy links to clipboard

## 📦 Installation

### Standard Installation

```bash
pip install buzzheavier
```

### Alpine Linux

```bash
# Install build dependencies first
apk add --no-cache gcc g++ musl-dev libffi-dev openssl-dev

# Install buzzheavier
pip install buzzheavier
```

### From Source

```bash
git clone https://github.com/cumulus13/buzzheavier
cd buzzheavier
pip install -e .
```

## 🔧 Configuration

First, set your account ID (get it from Buzzheavier dashboard):

```bash
buzz --set-account-id YOUR_ACCOUNT_ID
```

Configuration is stored in `buzz.ini`:

```ini
[buzzheavier]
api_base_url = https://buzzheavier.com/api
upload_base_url = https://w.buzzheavier.com
account_id = YOUR_ACCOUNT_ID
default_location_id = 
debug_mode = false
auto_copy_to_clipboard = false
show_progress = true
use_emoji = true
use_colors = true
request_timeout = 300
upload_chunk_size = 8192
```

## 📖 Usage

### 🔗 Generate Direct Download Links

Convert Buzzheavier URL to direct download link:

```bash
buzz https://buzzheavier.com/file/abc123
```

Generate and copy to clipboard:

```bash
buzz -c https://buzzheavier.com/file/abc123
```

Process multiple URLs:

```bash
buzz https://buzzheavier.com/file/abc123 https://buzzheavier.com/file/def456
```

### 👤 Account Operations

View account information:

```bash
buzz --account
```

### 🌍 Storage Locations

List available storage locations:

```bash
buzz --locations
```

### 📁 Directory Operations

List root directory:

```bash
buzz --list
```

List specific directory:

```bash
buzz --list-dir DIRECTORY_ID
```

Create new directory:

```bash
buzz --create-dir "My Folder" --parent-id PARENT_DIR_ID
```

Rename directory:

```bash
buzz --rename-dir "New Name" --dir-id DIRECTORY_ID
```

Move directory:

```bash
buzz --move-dir --dir-id DIRECTORY_ID --parent-id NEW_PARENT_ID
```

Delete directory:

```bash
buzz --delete-dir --dir-id DIRECTORY_ID
```

### 📤 File Upload

Upload file to root:

```bash
buzz --upload myfile.zip
```

Upload to specific directory:

```bash
buzz --upload myfile.zip --parent-id DIRECTORY_ID
```

Upload with storage location:

```bash
buzz --upload myfile.zip --location-id LOCATION_ID
```

Upload with note:

```bash
buzz --upload myfile.zip --note "Important backup file"
```

Upload with all options:

```bash
buzz --upload myfile.zip --parent-id DIR_ID --location-id LOC_ID --note "My Note"
```

### 📄 File Operations

Rename file:

```bash
buzz --rename-file "newname.zip" --file-id FILE_ID
```

Move file:

```bash
buzz --move-file --file-id FILE_ID --parent-id NEW_PARENT_ID
```

Update file note:

```bash
buzz --update-note "Updated description" --file-id FILE_ID
```

## 🎨 Features in Detail

### Progress Bars

All operations show beautiful progress bars with:
- ⏰ Time remaining
- 📊 Progress percentage
- 🔄 Spinner animations
- 🎯 Current operation status

### Emoji & Colors

The CLI uses emojis and colors for better visual feedback:
- ✅ Success messages in green
- ❌ Error messages in red
- ℹ️ Info messages in cyan
- ⚠️ Warning messages in yellow
- 📤 Upload operations
- 📥 Download operations
- 📁 Directory operations
- 📄 File operations

### Smart URL Handling

The link generator automatically:
- Adds `/download` to URLs if missing
- Fixes malformed URLs with multiple `//`
- Extracts file names from pages
- Handles redirects properly

## 🐍 Python API

You can also use Buzzheavier programmatically:

```python
from buzzheavier.buzz import Buzz

# Generate direct link
direct_url, name, error = Buzz.generate('https://buzzheavier.com/file/abc123')
if not error:
    print(f"Name: {name}")
    print(f"Direct URL: {direct_url}")

# Get account info
account = Buzz.get_account()

# Upload file
result = Buzz.upload_file('myfile.zip', note='Important file')

# List directory
contents = Buzz.get_directory('directory_id')

# Create directory
new_dir = Buzz.create_directory('parent_id', 'New Folder')
```

## 📋 Requirements

- Python >= 3.6
- argparse
- rich (for beautiful CLI)
- configset (for configuration)
- ctraceback (for better tracebacks)
- pydebugger (for debugging)
- requests (for HTTP requests)
- bs4 (BeautifulSoup for HTML parsing)
- parserheader (for HTTP headers)
- clipboard (for clipboard operations)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the GPL License - see the [LICENSE.md](LICENSE.md) file for details.

## 👨‍💻 Author

[Hadi Cahyadi](mailto:cumulus13@gmail.com)
    

[![Buy Me a Coffee](https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/cumulus13)

[![Donate via Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/cumulus13)
 
[Support me on Patreon](https://www.patreon.com/cumulus13)

## 🙏 Acknowledgments

- Buzzheavier for their excellent file hosting service
- Rich library for beautiful terminal output

## 📚 API Documentation

For more information about Buzzheavier API, visit:
- [Buzzheavier Developers](https://buzzheavier.com/developers)

## 🐛 Bug Reports

If you find a bug, please open an issue on GitHub with:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Your environment (OS, Python version, etc.)

## 💡 Feature Requests

Have an idea for a new feature? Open an issue with the `enhancement` label!

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

Created in 20 minutes with ❤️ by cumulus13
