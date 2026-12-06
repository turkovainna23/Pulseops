\# Network



\[English](#english) · \[Українська](#українська)



\---



\## English



\### Topology



```mermaid

flowchart LR

&#x20;   H\["Windows host<br/>192.168.56.1"]

&#x20;   S\["pulseops-srv<br/>192.168.56.10"]

&#x20;   L\["target-linux<br/>192.168.56.11"]

&#x20;   W\["target-win<br/>192.168.56.12"]

&#x20;   N\["NAT gateway<br/>10.0.2.2"]

&#x20;   I((Internet))

&#x20;   H --- S

&#x20;   H --- L

&#x20;   H --- W

&#x20;   S --- L

&#x20;   S --- W

&#x20;   S -->|"NAT 10.0.2.0/24"| N --> I

```



All lab hosts share the Host-only network `192.168.56.0/24` (static IPs, no DHCP). The server also has a NAT adapter for internet access.



\### Interfaces on pulseops-srv



| Interface | Network | Address | Notes |

|-----------|---------|---------|-------|

| `enp0s3` | NAT | 10.0.2.15/24 | DHCP; default route via 10.0.2.2 |

| `enp0s8` | Host-only | 192.168.56.10/24 | Static; lab network |



\### Listening ports on pulseops-srv



Checked with `ss -tulpn`:



| Port | Proto | Bind | Purpose |

|------|-------|------|---------|

| 22 | TCP | 0.0.0.0, \[::] | SSH |

| 53 | TCP/UDP | 127.0.0.53, 127.0.0.54 | Local DNS stub resolver (systemd-resolved) |

| 68 | UDP | 10.0.2.15 | DHCP client on the NAT adapter |



Planned service ports and firewall rules: see \[security.md](security.md).



\### Request path



Observed from pulseops-srv for `curl http://example.com`:



1\. \*\*DNS:\*\* the name is resolved through the local stub resolver (`127.0.0.53`) to IPv4/IPv6 addresses.

2\. \*\*TCP:\*\* the connection to port 80 leaves through the NAT adapter, default gateway `10.0.2.2`.

3\. \*\*HTTP:\*\* `GET /` returns `200 OK`.



Target path for PulseOps:



`Client → DNS (pulseops.lab → 192.168.56.10) → Nginx :80/:443 → PulseOps API → PostgreSQL`



\### Diagnostic commands



| Command | Use |

|---------|-----|

| `ip -br a` | Interfaces and addresses |

| `ip route` | Routing table, default gateway |

| `ping -c 3 <ip>` | Reachability and latency |

| `traceroute -n <ip>` | Hops to a destination |

| `dig <name> +short` | DNS resolution |

| `curl -v <url>` | Full HTTP request: DNS, TCP, headers |

| `ss -tulpn` | Listening ports and owning processes |



Note: behind the VirtualBox NAT, `traceroute` shows only the NAT gateway; the real path to the internet is hidden.



\---



\## Українська



\### Топологія



Усі хости лабораторії перебувають в одній Host-only мережі `192.168.56.0/24` (статичні IP, без DHCP). Сервер додатково має NAT-адаптер для доступу в інтернет. Схема наведена вище.



\### Інтерфейси на pulseops-srv



| Інтерфейс | Мережа | Адреса | Примітки |

|-----------|--------|--------|----------|

| `enp0s3` | NAT | 10.0.2.15/24 | DHCP; маршрут за замовчуванням через 10.0.2.2 |

| `enp0s8` | Host-only | 192.168.56.10/24 | Статична; мережа лабораторії |



\### Порти, що слухають, на pulseops-srv



Перевірено командою `ss -tulpn`:



| Порт | Протокол | Прив'язка | Призначення |

|------|----------|-----------|-------------|

| 22 | TCP | 0.0.0.0, \[::] | SSH |

| 53 | TCP/UDP | 127.0.0.53, 127.0.0.54 | Локальний DNS-резолвер (systemd-resolved) |

| 68 | UDP | 10.0.2.15 | DHCP-клієнт на NAT-адаптері |



Заплановані порти сервісів і правила фаєрвола: див. \[security.md](security.md).



\### Шлях запиту



Спостережений з pulseops-srv для `curl http://example.com`:



1\. \*\*DNS:\*\* ім'я розв'язується через локальний резолвер (`127.0.0.53`) в IPv4/IPv6-адреси.

2\. \*\*TCP:\*\* з'єднання з портом 80 іде через NAT-адаптер, шлюз за замовчуванням `10.0.2.2`.

3\. \*\*HTTP:\*\* `GET /` повертає `200 OK`.



Цільовий шлях для PulseOps:



`Клієнт → DNS (pulseops.lab → 192.168.56.10) → Nginx :80/:443 → PulseOps API → PostgreSQL`



\### Діагностичні команди



| Команда | Призначення |

|---------|-------------|

| `ip -br a` | Інтерфейси й адреси |

| `ip route` | Таблиця маршрутів, шлюз за замовчуванням |

| `ping -c 3 <ip>` | Доступність і затримка |

| `traceroute -n <ip>` | Вузли на шляху до цілі |

| `dig <name> +short` | Розв'язання DNS |

| `curl -v <url>` | Повний HTTP-запит: DNS, TCP, заголовки |

| `ss -tulpn` | Порти, що слухають, і процеси |



Примітка: за NAT VirtualBox `traceroute` показує лише NAT-шлюз, реальний шлях в інтернет прихований.

