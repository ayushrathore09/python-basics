import os
import datetime

# vars value are changing and it is not good for us so will define function here:
command = "df -h"
command = "date"
command = "uptime"


def check_command(command):
    print(os.system(command))

check_command("df -h")
check_command("uptime")
check_command("free -h")

# another library
def check_date_time():
    return datetime.datetime.today()

print(check_date_time())


