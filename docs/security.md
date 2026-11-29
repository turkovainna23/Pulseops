# Security

Baseline hardening applied to the PulseOps lab VMs.

## Principles

- Key-based SSH only; password login is disabled on all Linux VMs.
- Root login over SSH is disabled; work as a regular user with `sudo`.
- Firewall: deny all incoming by default, allow only what is needed from the lab network.
- No passwords, private keys or tokens in this repository (see `.gitignore`). Secrets go to `.env` files that are never committed.

## SSH

- Key type: ed25519, protected with a passphrase, generated on the host.
- The public key is added to `~/.ssh/authorized_keys` of user `devops` on each Linux VM (directory 700, file 600).
- Hardening is set in a drop-in file `/etc/ssh/sshd_config.d/01-hardening.conf`:

PasswordAuthentication no
PermitRootLogin no

The `01-` prefix matters: sshd uses the first value it reads, so this file must sort before cloud-init's `50-cloud-init.conf`.

Apply and verify:

```bash
sudo sshd -t && sudo systemctl restart ssh
sudo sshd -T | grep -E 'passwordauthentication|permitrootlogin'
```

Check from the host that passwords are really rejected (expected: `Permission denied (publickey)`):

```powershell
ssh -o PubkeyAuthentication=no devops@192.168.56.10
ssh -o PubkeyAuthentication=no devops@192.168.56.11
```

## Firewall (UFW)

Default policy: `deny incoming`, `allow outgoing`. Rules are limited to the host-only lab network 192.168.56.0/24.

pulseops-srv (192.168.56.10):

| Port | Protocol | Source | Purpose |
|------|----------|--------|---------|
| 22 | TCP | 192.168.56.0/24 | SSH |
| 80 | TCP | 192.168.56.0/24 | HTTP |
| 443 | TCP | 192.168.56.0/24 | HTTPS |
| 3000 | TCP | 192.168.56.0/24 | Grafana |
| 8080 | TCP | 192.168.56.0/24 | Zabbix web (planned) |
| 10051 | TCP | 192.168.56.0/24 | Zabbix server (trapper) |

target-linux (192.168.56.11):

| Port | Protocol | Source | Purpose |
|------|----------|--------|---------|
| 22 | TCP | 192.168.56.0/24 | SSH |
| 10050 | TCP | 192.168.56.10 only | Zabbix agent |

Always allow SSH before enabling UFW, otherwise you lock yourself out:

```bash
sudo ufw allow from 192.168.56.0/24 to any port 22 proto tcp
sudo ufw enable
sudo ufw status numbered
```

## Windows target

target-win (192.168.56.12): static IP, ICMPv4 echo allowed in Windows Firewall. Zabbix agent port 10050 will be opened only for 192.168.56.10 when the agent is installed.

## Recovery

Each VM has a `clean-base` snapshot (see [lab.md](lab.md)). Restore it to return to the hardened clean state.
