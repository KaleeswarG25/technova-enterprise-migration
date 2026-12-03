# TechNova Retail Systems
# On-Premises Infrastructure Inventory

## 1. Business Overview

Company: TechNova Retail Systems
Application: Retail Management System
Environment: On-Premises
Application Type: Monolithic REST API
Database: MySQL 8.0

## 2. Infrastructure Inventory

| Server | Purpose | Technology |
|---|---|---|
| ONPREM-APP-01 | Application | FastAPI |
| ONPREM-APP-02 | Application | FastAPI |
| ONPREM-DB-01 | Database | MySQL 8 |
| ONPREM-STORAGE-01 | Invoice storage | Local filesystem |

## 3. Application Dependencies

Application Server 1:
- Python 3.11
- FastAPI
- SQLAlchemy
- MySQL connector

Application Server 2:
- Python 3.11
- FastAPI
- SQLAlchemy
- MySQL connector

Database:
- MySQL 8
- Customers
- Products
- Orders

Storage:
- Local invoice directory

## 4. Network Information

Application Server 1: Port 8001
Application Server 2: Port 8002
Database Server: Port 3306

## 5. Current Limitations

- No managed database service
- No automated infrastructure provisioning
- Local file storage dependency
- No centralized monitoring
- No automated database disaster recovery
- Manual application deployment
- No cloud-native auto scaling

## 6. Migration Objectives

- Migrate application to AWS EC2
- Migrate MySQL to Amazon RDS
- Migrate invoices to Amazon S3
- Implement Application Load Balancer
- Implement Auto Scaling
- Introduce Infrastructure as Code
- Implement centralized monitoring
- Establish backup and recovery strategy

## 7. Migration Strategy

Initial strategy: Rehost application servers,
replatform database and migrate file storage.

Migration execution will be finalized after
dependency assessment and compatibility testing.
