# Application Monitoring Dashboard

This repository demonstrates a monitoring dashboard for an application using **Prometheus** and **Grafana**. It tracks metrics like request rate, response time, and error counts, allowing DevOps teams to monitor service health in real-time.

## Features
- Collects application metrics via Prometheus.
- Visualizes metrics in Grafana dashboards.
- Tracks key KPIs: uptime, response time, errors, deployment metrics.

## Setup

### Prerequisites
- Docker & Docker Compose installed.

### Run
```bash
git clone https://github.com/Kaitlyn-Fortuna/Application-Monitoring-Dashboard
cd application-monitoring-dashboard
docker-compose up -d
