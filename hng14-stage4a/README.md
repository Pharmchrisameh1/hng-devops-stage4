# SwiftDeploy

A declarative deployment automation tool for HNG Stage 4A.

## Features

- Declarative YAML manifest
- Auto-generates nginx.conf
- Auto-generates docker-compose.yml
- Deploys Docker stack
- Canary/stable promotion
- Health checks
- Chaos testing

---

## Project Structure

- manifest.yaml
- swiftdeploy
- app/
- templates/
- generated/

---

## Requirements

- Docker
- Docker Compose
- Python 3
- Nginx

---

## Setup

```bash
git clone <repo>
cd hng14-stage4a
