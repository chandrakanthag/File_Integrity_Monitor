#!/usr/bin/env python3

from pathlib import Path
import hashlib
from datetime import datetime
import os, time, stat, pwd
import json
#--------------------
import requests, os
from dotenv import load_dotenv

Mcount = 0
FRcount = 0
MDcount = 0
Rcount = 0
Ccount = 0
Dcount = 0
#-----------------------
path_To_Baseline = Path("/home/kali/Baseline.json")
path_To_Log = Path("/home/kali/Log.json")
path_To_Secure_Folder = Path("/home/kali/Secure_Folder") # Means The Folder You Need to be Ensure the Integrity
flage = 0
def Log_d(file, Status):
   with open(path_To_Log, "a") as log:
  
      time = datetime.now().strftime("%d-%m-%Y %H:%M:%S.%f")
      if Status == "Deleted" :
         Detls = {
            "Log Time" : time,
            "Filename" : file,
            "Hash Value" : baseline[file]["Hash Value"],
            "Change Time" : None,
            "Inode ID" : None,
            "Size" : None,
            "Owner" : None,
            "Permission" : None,
            "Status" : Status
            }
         log.write(json.dumps(Detls) + "\n")
      else :
         File_hash = hashlib.sha256(file.read_bytes()).hexdigest()
         size = os.path.getsize(file)
         ctime = datetime.fromtimestamp(os.stat(file).st_ctime).strftime("%d-%m-%Y %H:%M:%S.%f")
         inod = os.stat(file).st_ino 
         per = stat.filemode(os.stat(file).st_mode)
         usr = pwd.getpwuid((os.stat(file)).st_uid).pw_name
         
         Detls = {
            "Log Time" : time,
            "Filename" : file.name,
            "Hash Value" : File_hash,
            "Change Time" : ctime,
            "Inode ID" : inod,
            "Size" : size,
            "Owner" : usr,
            "Permission" : per,
            "Status" : Status
            }
         log.write(json.dumps(Detls) + "\n")
   
baseline = {}
with open(path_To_Baseline,"r") as f:
   for line in f:
      record = json.loads(line)
      baseline[record["Filename"]] = record
      
baseline_inodes = { rec["Inode ID"]: name for name, rec in baseline.items() } 
seen = set()

for file in Path(path_To_Secure_Folder).rglob("*"):
   if not file.is_file():
      continue

   seen.add(file.name)
   
   current_hash = hashlib.sha256(file.read_bytes()).hexdigest()
   current_inod = os.stat(file).st_ino
   current_ctime = datetime.fromtimestamp(os.stat(file).st_ctime).strftime("%d-%m-%Y %H:%M:%S.%f")
   
   if file.name in baseline :
      if current_hash != baseline[file.name]["Hash Value"]:
         Log_d(file, "Modified")
         flage = 1
         Mcount = Mcount+1
      elif current_inod != baseline[file.name]["Inode ID"]:
         Log_d(file, "File Replaced")
         flage = 1
         FRcount = FRcount+1
      elif current_ctime != baseline[file.name]["Change Time"]:
         Log_d(file, "MetaData Changed")
         flage = 1
         MDcount = MDcount+1
   else :
      if current_inod in baseline_inodes :
         Log_d(file, "Renamed")
         flage = 1
         Rcount = Rcount+1
      else :
         Log_d(file, "Created")
         flage = 1
         Ccount = Ccount+1

         
for n in baseline :
   if n not in seen:
      Log_d(n, "Deleted")
      flage = 1
      Dcount = Dcount+1
         
if flage == 1:
   with open(path_To_Log, "a") as log:
      log.write("\n")
print("Scan Completed!\nResult Loged.")
#--------------------------------------------------

load_dotenv()

email = os.getenv("JIRA_EMAIL")
token = os.getenv("JIRA_API_TOKEN")
domain = os.getenv("JIRA_DOMAIN")

SERVICE_DESK_ID = "1"
REQUEST_TYPE_ID = "1"

if flage == 1: 

    try:
        url = f"https://{domain}/rest/servicedeskapi/request"

        payload = {
            "serviceDeskId": SERVICE_DESK_ID,
            "requestTypeId": REQUEST_TYPE_ID,
            "requestFieldValues": {
                "summary": f"Integriy Issue Find in {Mcount+FRcount+MDcount+Rcount+Ccount+Dcount} File",
                "description": f"Alert In /home/kali/Desktop/Secure Directory!\nUnauthorized File Modification Detected!\nFile Modification Found = {Mcount}\nFile Replace Found = {FRcount}\nFile MetaData Change Found = {MDcount}\nFile Renamed Found = {Rcount}\nFile Created Found = {Ccount}\nFile Deleted Found = {Dcount}\n"
            }
        }

        headers = {"Accept": "application/json", "Content-Type": "application/json"}

        r = requests.post(url, json=payload, headers=headers, auth=(email, token))

    
    except requests.exceptions.ConnectionError as e:
     # Handle specific connection issues (DNS failure, refused connection, etc.)
       print("Network connection error.")
    except requests.exceptions.Timeout as e:
     # Handle request timeouts
       print("Request timed out.")
    except requests.exceptions.HTTPError as e:
     # Handle bad HTTP status codes (e.g., 404 Not Found, 500 Server Error)
       print("HTTP error occurred.")
    except requests.exceptions.RequestException as e:
     # Handle any other exceptions from the requests library
       print("An unexpected request error occurred.")
    else:
     # Code to run if the try block completes WITHOUT an exception
       print("Request successful, status code:", r.status_code)
    finally:
     # Code that always runs, useful for cleanup (e.g., closing a connection)
       print("Execution complete.")
