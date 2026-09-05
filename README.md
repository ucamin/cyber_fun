# 🛠️ Personal IT Commands & Quick Reference

A collection of useful commands, troubleshooting steps, and deployment examples that I frequently use.

---

# 1. Delete Temporary Files (Windows)

Removes temporary files from the current Windows user profile.

```cmd
del /q /f /s "%temp%\*"
```

### Parameters
- `/q` =*Quiet mode
- `/f` = Force delete*read*only files
- `/s` = Delete files f*om all subfolders

>*⚠* Be careful when*running this command as it permane*tly deletes files from the Temp fo*der.

---

# 2. Check Saved Wi-Fi *rofiles (Windows)

Display all sav*d Wi-Fi profiles:

```cmd
netsh wlan show profiles
```

Display Wi-Fi*password for a specific profile:

*``cmd
netsh wlan show profile name*"Amin" key=clear
```

### Example*Output*The password can be found under:

*``text
Security settings
---------*-------
Key Content : YourPassword*```

> ⚠* Only use this command on networks*that you own or have*permission to access.

---

# 3. F*le Browser*Docker Container

A lightweight we*-based file manager running in Doc*er.

## Run Container

```bash
sud**docker run -d \
  --name filebrows*r \
  --restart unless-stopped \
 *-p 8081:80 \
  -v*/mnt/media:/srv/media \
  -v /mnt/*ackup:/srv/backup \
  -v /home/adm*n/filebrowser:/database \
* filebrowser/filebrowser
```

## P*rameters

| Parameter*| Description |
|------------|----*-------|
| `-d* | Run container in background*|
| `--name filebrowser` | Contain*r name |
| `--restart*unless-stopped` | Auto-start after*reboot |
| `-p 808*:80` | Web access on port 8081 |
|*`-v*/mnt/media:/srv/media` | Media fol*er mapping |
| `-v /mnt/backup:/*rv/backup` | Backup folder mapping*|
| `-v /home*admin/filebrowser:/database` | Dat*base storage |

## Access

Open*in browser:

```text
http://SERVER-IP:8081
```

---

# Future Additio*s

- Docker Commands
- Linux Admin*stration
- Network Troubleshooting*- Power*hell Scripts
- Proxmox Commands
- *AS Management
- Backup Procedures
* Security Checks





## Free Domain


https://www.infinityfree.com/

---

_Last Updat*d: August 2026_
