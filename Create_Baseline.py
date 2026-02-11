#!/usr/bin/env python3

from pathlib import Path
from datetime import datetime
import hashlib, os, time, stat, json

path_To_Baseline = Path("/home/kali/Baseline.json")
path_To_Secure_Folder = Path("/home/kali/Secure_Folder") # Means The Folder You Need to be Ensure the Integrity

with open(path_To_Baseline,"w") as code:
   for file in Path(path_To_Secure_Folder).rglob("*"):
      if file.is_file():  
         time = datetime.now().strftime("%d-%m-%Y %H:%M:%S.%f")
         file_hash = hashlib.sha256(file.read_bytes()).hexdigest()
         size = os.path.getsize(file)
         ctime = datetime.fromtimestamp(os.stat(file).st_ctime).strftime("%d-%m-%Y %H:%M:%S.%f")
         inod = os.stat(file).st_ino 
         per = stat.filemode(os.stat(file).st_mode)
         
         log = {
            "Log Time" : time,
            "Filename" : file.name,
            "Hash Value" : file_hash,
            "Change Time" : ctime,
            "Inode ID" : inod,
            "Size" : size,
            "Permission" : per
         }
         code.write(json.dumps(log) + "\n")
