# PulseOps Lab

Local virtual lab for the PulseOps monitoring project (VirtualBox on Windows 11).

## Host

| Item | Value |
|------|-------|
| OS | Windows 11 |
| RAM | 16 GB |
| Hypervisor | VirtualBox 7.0.26 |

## Networks

| Adapter | Type | Purpose |
|---------|------|---------|
| Adapter 1 | NAT | Internet access for VMs (10.0.2.0/24, DHCP) |
| Adapter 2 | Host-only | Lab network 192.168.56.0/24 (host: 192.168.56.1, DHCP disabled) |

All lab traffic between the host and VMs goes through the host-only network with static IPs.

## Virtual machines

| VM | OS | CPU / RAM / Disk | Host-only IP | Role |
|----|----|------------------|--------------|------|
| pulseops-srv | Ubuntu Server 24.04.5 LTS | 2 / 4 GB / 25 GB | 192.168.56.10 | Monitoring server (Zabbix, Grafana - planned) |
| target-linux | Ubuntu Server 24.04.5 LTS | 1 / 1 GB / 10 GB | 192.168.56.11 | Monitored Linux target |
| target-win | Windows Server 2025 Evaluation (Desktop Experience) | 2 / 3 GB / 50 GB | 192.168.56.12 | Monitored Windows target |

## Access

- Linux VMs: SSH with key authentication only, user `devops` (see [security.md](security.md)).
- Windows VM: static IP, ICMP allowed; RDP/WinRM and Zabbix agent are planned.
- Credentials are not stored in this repository.

## Snapshots

| VM | Snapshots |
|----|-----------|
| pulseops-srv | fresh-install, hostonly-ready, clean-base |
| target-linux | clean-base |
| target-win | clean-base |

`clean-base` = fresh OS, static IP, SSH keys, firewall configured. Restore tested on target-linux.

## Connectivity check

Verified: host <-> all three VMs, target-win -> pulseops-srv / target-linux, pulseops-srv -> target-linux / target-win (ICMP).

## Names

Static name resolution through the `hosts` file (`/etc/hosts` on pulseops-srv, `C:\Windows\System32\drivers\etc\hosts` on the Windows host).

| Name | IP | Host |
|------|----|------|
| `pulseops.lab` | 192.168.56.10 | pulseops-srv (Nginx / PulseOps API) |
| `zabbix.lab` | 192.168.56.10 | pulseops-srv (Zabbix web, planned) |
| `target-linux.lab` | 192.168.56.11 | target-linux |
| `target-win.lab` | 192.168.56.12 | target-win |

Check: `getent hosts pulseops.lab` and `ping pulseops.lab`. The lookup order is set by `hosts: files dns` in `/etc/nsswitch.conf`, so `/etc/hosts` is consulted before DNS. On Ubuntu, `dig` and `nslookup` query the local resolver (`127.0.0.53`), which also serves these entries.

## Імена

Статичне розв'язання імен через файл `hosts` (`/etc/hosts` на pulseops-srv, `C:\Windows\System32\drivers\etc\hosts` на Windows-хості).

| Ім'я | IP | Хост |
|------|----|------|
| `pulseops.lab` | 192.168.56.10 | pulseops-srv (Nginx / PulseOps API) |
| `zabbix.lab` | 192.168.56.10 | pulseops-srv (Zabbix web, заплановано) |
| `target-linux.lab` | 192.168.56.11 | target-linux |
| `target-win.lab` | 192.168.56.12 | target-win |

Перевірка: `getent hosts pulseops.lab` і `ping pulseops.lab`. Порядок пошуку задає `hosts: files dns` у `/etc/nsswitch.conf`, тому `/etc/hosts` перевіряється раніше за DNS. В Ubuntu `dig` і `nslookup` звертаються до локального резолвера (`127.0.0.53`), який також віддає ці записи.