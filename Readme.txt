-----------------------------------------------------------------------------------------------------------------
# 🔐 File Integrity Monitoring Tool (Python)

This project is a simple **File Integrity Monitoring (FIM)** tool built using Python.  
It helps detect **unauthorized changes** in important files and folders on a Linux system.

The tool creates a baseline of files and later compares the current state with the baseline to find:

- ✅ Modified files (hash change)
- 🔁 Replaced files (inode change)
- ✏️ Renamed files (inode tracking)
- 🧩 Metadata changes (ctime change)
- ➕ Newly created files
- ❌ Deleted files

It also logs all changes in JSON format and can send alerts to **JIRA Service Desk**.

-----------------------------------------------------------------------------------------------------------------

## 📂 Project Structure

## ⚙️ Requirements

- Python 3.10+
- Linux (tested on Kali Linux)

Install dependencies:

```bash
pip install requests python-dotenv

-----------------------------------------------------------------------------------------------------------------

🔧 Configuration

Edit these paths in both scripts:

path_To_Baseline = Path("/home/kali/Baseline.json")
path_To_Log = Path("/home/kali/Log.json")
path_To_Secure_Folder = Path("/home/kali/Secure_Folder")

Update .env file (for JIRA alert integration):

-----------------------------------------------------------------------------------------------------------------

▶️ How to Use

1️⃣ Create baseline (run once)

./Create_Baseline.py

2️⃣ Run integrity scan

This checks for changes and logs alerts.

./Integrity_Check.py

-----------------------------------------------------------------------------------------------------------------

🔐 Why File Integrity Monitoring?

File Integrity Monitoring (FIM) is a security mechanism that continuously checks important files and directories to ensure they have not been tampered with. It compares the current state of files with a trusted baseline and generates alerts when it detects unauthorized changes such as file modifications, file replacements, metadata changes, newly created files, or deleted files. This helps identify malware activity, insider threats, accidental changes, and early signs of compromise, allowing faster incident response and system protection.

-----------------------------------------------------------------------------------------------------------------

⚒️ How it Works:

This File Integrity Monitoring (FIM) tool does not rely only on cryptographic hash comparison. During the baseline phase, it records multiple file attributes such as the SHA-256 hash, inode ID, change time (ctime), file size, owner, and permissions. During each scan, the current file state is compared with this baseline.

By combining hash verification with inode tracking and metadata checks, the tool can accurately detect different types of changes:

Hash change identifies file content modification (tampering or malware changes).

Inode ID change helps detect file replacement and renaming, even if the filename remains the same.

Change time (ctime) detects metadata changes such as permission or ownership modifications.

This multi-layered approach makes the monitoring more reliable and secure than using hashing alone, because attackers may try to replace or rename files to evade simple integrity checks. Using inode and metadata validation helps catch such evasion techniques and improves overall detection accuracy.

-----------------------------------------------------------------------------------------------------------------

📣 What is JIRA and Why is it Used Here?

JIRA is an issue tracking and ticketing platform widely used by IT teams, SOC teams, and DevOps teams to manage incidents, tasks, and service requests.

In this project, JIRA is used to automatically create a security incident ticket whenever the File Integrity Monitoring (FIM) tool detects unauthorized changes in protected files.

🔹 Why use JIRA for alerts?

Instead of just printing alerts in the terminal or writing logs to a file, integrating JIRA provides:

🚨 Centralized incident tracking – every security alert becomes a ticket

👥 Team visibility – security teams can see, assign, and track incidents

📝 Audit trail – each alert is recorded with details for future investigation

⚡ Faster response – alerts go directly into the team’s workflow

🔄 Integration with SOC processes – fits real-world incident response practices

🔹 Real-world use case

In real organizations, when unauthorized file changes are detected on a server, an incident ticket is created in tools like JIRA so the SOC or IT security team can investigate, assign ownership, and track remediation. This project simulates that real-world workflow by sending FIM alerts directly to JIRA.

-----------------------------------------------------------------------------------------------------------------

🧑‍💻 Author

Chandrakanth A G
Cybersecurity & Python Automation Learner

GitHub: https://github.com/chandrakanthag
Website: https://chandrakanthag.github.io/CHANDRAKANTH-A-G/
LinkedIn: https://www.linkedin.com/in/chandrakanth-a-g/

-----------------------------------------------------------------------------------------------------------------
