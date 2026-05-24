import subprocess
import re

def get_wifi_profiles():
    # Run the command to get Wi-Fi profiles
    command = "netsh wlan show profiles"
    output = subprocess.check_output(command, shell=True).decode(errors = 'ignore')

    profiles = re.findall(r"All User Profile\s*:\s*(.*)", output)
    return profiles

def get_wifi_password(profile):
    try:
        # run command to get the wifi password for the given profiles

        command = f'netsh wlan show profile name="{profile}" key=clear'
        output = subprocess.check_output(command, shell=True).decode( errors='ignore')

        password = re.search(r"Key Content\s*:\s*(.*)", output)

        if password:
            return password.group(1)
        else:
            return "No password found or profile is open network."
    except:
        return "error"
    
print("\nSaved Wifi Passwords:\n")

profiles = get_wifi_profiles()

for profile in profiles:
    password = get_wifi_password(profile)
    print(f"wifi name : {profile}")
    print(f"wifi password : {password}")
    print("-" * 40)


        