# userscript-auto
#Linux User Creation Automation Script
#About

This is a simple Python script that automates basic Linux user management tasks. Instead of manually running multiple terminal commands, the script creates a new user, generates a home directory, creates a text file inside it, writes content to the file, and assigns proper ownership.

The purpose of this project is to practice Linux administration and understand how Python can interact with system-level commands.

What the Script Does

Takes a username as input
Creates a new Linux user with a home directory
Creates a file named linuxuser.txt inside the user’s home directory
Writes a confirmation message into the file
Changes file ownership to the created user
Displays the directory contents to verify everything

How to Run
Save the script as create_user.py
Run it with sudo privileges:
sudo python3 create_user.py
Administrative access is required because user creation needs root permissions.

Requirements
Linux system (Ubuntu recommended)
Python 3
Sudo access
