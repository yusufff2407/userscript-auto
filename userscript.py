import os

# username creation
username = input("Enter username: ").strip()

# Create user with home directory
os.system(f"sudo useradd -m {username}")

# Create file inside user home directory
os.system(f"sudo touch /home/{username}/linuxuser.txt")

# Add content inside the file
os.system(f"echo 'succesfully created user and txt file' > /home/{username}/linuxuser.txt")

# Change ownership of the file to the user
os.system(f"sudo chown {username}:{username} /home/{username}/linuxuser.txt")

# command to check if user succesfully created
os.system(f"ls -l /home/{username}")

print("thank you for the opportunity <3")