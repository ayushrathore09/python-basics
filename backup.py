# creating baclup of folder using python
# first compress the folder than take the backup to reduce the size.

import shutil
import datetime
import os

def backup_file(source,destination):
    today = datetime.date.today()
    backup_file_name= os.path.join(destination,f"backup_{today}.tar.gz")
    shutil.make_archive(backup_file_name.replace("tar.gz",""),'gztar',source)


source= "/home/ayush/python/python-basics"
destination= "/home/ayush/python/python-basics/backups"
backup_file(source,destination)