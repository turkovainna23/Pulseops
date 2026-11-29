# Linux cheatsheet

Commands practiced in the PulseOps lab (Ubuntu Server 24.04).

## Services (systemd)

```bash
systemctl status ssh                              # state of a service
systemctl list-units --type=service --state=running   # all running services
sudo systemctl restart ssh                        # restart
sudo systemctl enable --now <service>             # start now and on boot
```

## Logs

```bash
sudo journalctl -u ssh -n 20 --no-pager           # last 20 lines for a unit
sudo journalctl -u ssh -f                         # follow live
sudo journalctl -p err -b                         # errors since last boot
```

## Network and ports

```bash
ip a                                              # interfaces and IPs
ping -c 4 192.168.56.11                           # connectivity check
sudo ss -tulpn                                    # listening ports and processes
curl -I https://example.com                       # HTTP headers of a site
```

## Disk, memory, processes

```bash
df -h                                             # disk usage
free -h                                           # memory usage
top                                               # live processes (quit: q)
ps aux | grep ssh                                 # find a process
```

## Files and permissions

```bash
ls -l                                             # list with permissions
chmod 600 file                                    # owner read/write only
chmod +x script.sh                                # make executable
chown devops:devops file                          # change owner
mkdir -p ~/dir && cd ~/dir
```

Permission digits: r=4, w=2, x=1. Example: 600 = owner rw, others none; 755 = owner rwx, others rx.

## Cron (scheduled jobs)

```bash
crontab -e                                        # edit jobs
crontab -l                                        # list jobs
crontab -r                                        # remove all jobs
```

Format: `m h dom mon dow command`. Example, every minute: `* * * * * date >> ~/cron_test.log`

## Firewall (UFW)

```bash
sudo ufw status numbered
sudo ufw allow from 192.168.56.0/24 to any port 22 proto tcp
sudo ufw delete <number>
sudo ufw enable
```

## SSH

```bash
ssh devops@192.168.56.10                          # connect
scp devops@192.168.56.10:~/file.sh ./file.sh      # copy from VM to host
sudo sshd -t                                      # validate sshd config
sudo sshd -T | grep passwordauthentication        # effective setting
```

## Editor (nano)

Save: Ctrl+O, Enter. Exit: Ctrl+X. Cut line:
