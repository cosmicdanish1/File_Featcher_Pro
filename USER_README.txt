================================================================================
                        FILE FETCHER PRO
                    SSH/SFTP File Transfer Tool
                    
                    Created by: Md Danish Qureshi
                    Contact: +91 7692829866
================================================================================

VERSION: 2.0
PLATFORM: Windows 10/11

================================================================================
WHAT IS THIS?
================================================================================

File Fetcher Pro helps you download and upload files from private servers
through a gateway (bastion host) using SSH/SFTP.

Perfect for:
- Accessing files on private servers
- Downloading data from secure environments
- Uploading files to remote servers
- Managing files through jump hosts

================================================================================
REQUIREMENTS
================================================================================

- Windows 10 or Windows 11
- SSH key files (.pem format)
- Network access to your gateway server
- Server credentials (host, username, key file)

================================================================================
QUICK START
================================================================================

1. FIRST TIME SETUP:
   - Double-click FileFetcherPro.exe
   - Fill in Gateway Server details (host, user, key file)
   - Fill in Private Server details (host, user, key file)
   - Click "Save" button and name your profile
   - Click "Connect to Server"

2. NEXT TIME:
   - Double-click FileFetcherPro.exe
   - Select your profile from dropdown
   - Click "Load" button
   - Click "Connect to Server"
   - Done!

================================================================================
HOW TO USE
================================================================================

SAVE A PROFILE:
1. Fill in all connection details
2. Click "Save" button (top left)
3. Enter a profile name (e.g., "Production Server")
4. Profile saved! You won't need to fill this again

LOAD A PROFILE:
1. Select profile from dropdown
2. Click "Load" button
3. All fields auto-fill
4. Click "Connect"

CONNECT TO SERVER:
1. Click "Connect to Server" button
2. Wait for connection (watch logs)
3. Status changes to "Connected" (green)
4. Files appear automatically

BROWSE FILES:
- Double-click folders to open them
- Click "Up" button to go to parent folder
- Type path and click "Browse" to navigate
- Click "Refresh" to reload current folder

DOWNLOAD A FILE:
1. Click on a file (single click)
2. Click "Download Selected File" button
3. Choose where to save
4. Watch progress in logs
5. Done!

UPLOAD A FILE:
1. Make sure you're connected
2. Navigate to destination folder
3. Click "Upload File to Server" button
4. Select file from your computer
5. Confirm upload
6. Watch progress in logs
7. File appears in list!

================================================================================
TROUBLESHOOTING
================================================================================

PROBLEM: Can't connect to gateway
SOLUTION: 
- Check gateway host IP is correct
- Verify username is correct
- Make sure .pem file path is correct
- Check network connection

PROBLEM: Can't find .pem file
SOLUTION:
- Click the folder icon (📁) next to key field
- Browse to your .pem file location
- Select the file

PROBLEM: Connection timeout
SOLUTION:
- Check if servers are running
- Verify firewall isn't blocking
- Try increasing timeout (contact support)

PROBLEM: Can't see files
SOLUTION:
- Make sure status shows "Connected"
- Click "Refresh" button
- Try different path (e.g., /home/ubuntu)

PROBLEM: Download fails
SOLUTION:
- Make sure you selected a FILE (not folder)
- Check you have write permissions on local drive
- Verify enough disk space

PROBLEM: Upload fails
SOLUTION:
- Check you have write permissions on server
- Verify file isn't too large
- Check network connection

================================================================================
FEATURES
================================================================================

✓ Save unlimited connection profiles
✓ Quick switch between servers
✓ Browse remote files and folders
✓ Download files with progress tracking
✓ Upload files to server
✓ Activity logs with timestamps
✓ Clean, modern interface
✓ No installation required
✓ Portable - run from anywhere

================================================================================
TIPS & TRICKS
================================================================================

- Save profiles for different servers
- Use descriptive profile names
- Double-click folders for quick navigation
- Watch the logs to see what's happening
- Click "Clear" to clean up logs
- Keep your .pem files in a safe location

================================================================================
SECURITY
================================================================================

- All connections use SSH encryption
- Passwords are never stored
- .pem files stay on your computer
- Profiles don't save key file contents
- Always keep your .pem files secure

================================================================================
SUPPORT
================================================================================

Created by: Md Danish Qureshi
Contact: +91 7692829866

If you need help:
1. Check the logs at bottom of window
2. Verify all connection details are correct
3. Test network connectivity
4. Contact: +91 7692829866

================================================================================
VERSION HISTORY
================================================================================

Version 2.0:
- Save/load connection profiles
- Upload files to server
- Improved UI with 2-column layout
- Activity logs with timestamps
- Better error messages
- Progress tracking for transfers

Version 1.0:
- Initial release
- Basic download functionality

================================================================================

Thank you for using File Fetcher Pro!

================================================================================
