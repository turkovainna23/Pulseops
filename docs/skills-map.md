# Skills Map

[English](#english) · [Українська](#українська)

---

## English

Where each technology is applied in PulseOps.

| Area | Technology | Where in the repository | Status |
|------|------------|-------------------------|--------|
| Linux and security | Ubuntu Server, key-only SSH, UFW | [security.md](security.md), [linux-cheatsheet.md](linux-cheatsheet.md) | Done |
| Virtualization | VirtualBox lab: 3 VMs, snapshots | [lab.md](lab.md) | Done |
| Networking and DNS | NAT and Host-only, hosts-file names, diagnostics | [network.md](network.md), [lab.md](lab.md) | Done |
| Git workflow | Branches, pull requests, merge, rebase, conflicts | [git-cheatsheet.md](git-cheatsheet.md) | Done |
| Bash | Site availability check | [check_site.sh](../scripts/check_site.sh) | Done |
| Python | requests, argparse, logging, pytest | [check_site.py](../scripts/check_site.py), [tests/](../tests) | Done |
| YAML and JSON | yamllint, jq | [.yamllint](../.yamllint), [yaml-json.md](yaml-json.md) | Done |
| Application | FastAPI, PostgreSQL | `app/` | Planned |
| Containers | Docker, Docker Compose, Nginx | `Dockerfile`, `docker-compose.yml` | Planned |
| CI/CD | GitHub Actions, GHCR | `.github/workflows/` | Planned |
| Monitoring | Prometheus, Grafana, Loki, Zabbix | `monitoring/`, `grafana/`, `zabbix/` | Planned |
| Alerting | Alertmanager, Telegram | `monitoring/alertmanager.yml` | Planned |
| Automation | Ansible | `ansible/` | Planned |
| Orchestration and IaC | k3s, Helm, Terraform | `k8s/`, `helm/`, `terraform/` | Planned |

---

## Українська

Де кожна технологія застосована в PulseOps.

| Напрям | Технологія | Де в репозиторії | Статус |
|--------|------------|------------------|--------|
| Linux і безпека | Ubuntu Server, SSH лише за ключами, UFW | [security.md](security.md), [linux-cheatsheet.md](linux-cheatsheet.md) | Готово |
| Віртуалізація | Лабораторія VirtualBox: 3 VM, знімки | [lab.md](lab.md) | Готово |
| Мережі та DNS | NAT і Host-only, імена через hosts, діагностика | [network.md](network.md), [lab.md](lab.md) | Готово |
| Git-процес | Гілки, pull request, merge, rebase, конфлікти | [git-cheatsheet.md](git-cheatsheet.md) | Готово |
| Bash | Перевірка доступності сайту | [check_site.sh](../scripts/check_site.sh) | Готово |
| Python | requests, argparse, logging, pytest | [check_site.py](../scripts/check_site.py), [tests/](../tests) | Готово |
| YAML і JSON | yamllint, jq | [.yamllint](../.yamllint), [yaml-json.md](yaml-json.md) | Готово |
| Застосунок | FastAPI, PostgreSQL | `app/` | Заплановано |
| Контейнери | Docker, Docker Compose, Nginx | `Dockerfile`, `docker-compose.yml` | Заплановано |
| CI/CD | GitHub Actions, GHCR | `.github/workflows/` | Заплановано |
| Моніторинг | Prometheus, Grafana, Loki, Zabbix | `monitoring/`, `grafana/`, `zabbix/` | Заплановано |
| Алерти | Alertmanager, Telegram | `monitoring/alertmanager.yml` | Заплановано |
| Автоматизація | Ansible | `ansible/` | Заплановано |
| Оркестрація та IaC | k3s, Helm, Terraform | `k8s/`, `helm/`, `terraform/` | Заплановано |