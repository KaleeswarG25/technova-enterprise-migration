# TechNova Enterprise Cloud Migration

Enterprise application and database migration
from an on-premises-style infrastructure to AWS.

## Project Overview

This project simulates an enterprise retail company
migrating its legacy application infrastructure
and database to Amazon Web Services.

## Current Architecture

- Two FastAPI application servers
- MySQL 8 database
- Docker Compose infrastructure
- Local invoice storage
- Shared relational database

## Technology Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Docker
- Docker Compose
- PowerShell

## Application Features

- Customer management
- Product inventory
- Order creation
- Invoice uploads
- Database health monitoring
- Multiple application instances

## Project Phases

| Phase | Description | Status |
|---|---|---|
| 1 | On-premises simulation | In progress |
| 2 | Infrastructure discovery | Planned |
| 3 | AWS landing zone | Planned |
| 4 | Application migration | Planned |
| 5 | Database migration | Planned |
| 6 | Storage migration | Planned |
| 7 | Application modernization | Planned |
| 8 | Cutover and DNS | Planned |
| 9 | Production readiness | Planned |
| 10 | Documentation and delivery | Planned |

## Local Deployment

```powershell
docker compose build
docker compose up -d
docker compose ps
```

## API Documentation

- http://localhost:8001/docs
- http://localhost:8002/docs

## Objective

Build a production-oriented enterprise migration
portfolio demonstrating application migration,
database migration, AWS infrastructure,
automation, security and operational readiness.
###