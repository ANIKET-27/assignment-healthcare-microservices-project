# 🏥 Healthcare Backend System - Microservices with Django

A backend system for a healthcare application, designed to **demonstrate a modern microservices architecture** using Django and best practices in distributed system design.  
This project highlights **service-oriented design**, **event-driven communication**, and **centralized API management**.

---

## 🎯 Objective
The goal of this project is to build a **secure, multi-tenant backend** where:
- Users can **register and log in**.
- Doctors can be created, updated, and managed.
- Patients can be created, updated, and securely managed by their owners.
- Relationships between doctors and patients can be created and maintained.

The architecture ensures **high availability, scalability, and separation of concerns** by decoupling responsibilities into independent services.

---

## 🏗 System Architecture
This project follows a **microservices architecture**, where each business domain is encapsulated in its own Django service.

### Communication Model
- **Service Discovery** → Handled by [HashiCorp Consul](https://www.consul.io/).
- **Event Bus** → Asynchronous communication via [RabbitMQ](https://www.rabbitmq.com/).
- **API Gateway** → A single entry point for all client requests, built with Django.

---

## 🛠 Core Technologies
- **Backend Framework**: Django + Django REST Framework  
- **Database**: PostgreSQL  
- **Service Discovery**: HashiCorp Consul  
- **Event Bus**: RabbitMQ  
- **Containerization**: Docker & Docker Compose  
- **API Gateway**: Django (custom gateway service)

---

## 🧩 The Services
- **API Gateway**  
  The single entry point for all clients. Handles authentication, JWT validation, and routes traffic to downstream services using Consul.

- **Authentication Service**  
  Manages user registration and login, issues **JWT tokens**, and validates credentials.

- **Doctor Service**  
  Handles CRUD operations for doctor profiles.  
  Publishes events to **RabbitMQ** when doctor details change (e.g., inactive/active).

- **Patient Service**  
  Manages patient records.  
  Multi-tenant → ensures users can only access their own patients.

- **Mapping Service**  
  Maintains relationships between patients and doctors.  
  Subscribes to events from **Doctor Service** to keep data consistent.

---

## ✨ Features
- **JWT Authentication** → Secure login & registration.  
- **Service Discovery** → Services auto-register with Consul.  
- **Event-Driven Architecture** → RabbitMQ enables decoupling.  
- **Centralized API Gateway** → One interface for all clients.  
- **Multi-Tenancy** → Patient & mapping data restricted to each user.  
- **Soft Deletes** → Doctors marked inactive instead of hard delete.  
- **Scalability** → Each service is independently deployable & scalable.  

---

## 🚀 Improvements (Future Work)
- Role-based authorization (e.g., only admins can manage doctors).  
- Centralized logging & monitoring (ELK stack / Grafana).  
- CI/CD pipelines for automated deployments.  
- Kubernetes for production-grade orchestration.

---

## 👨‍💻 Author
Assignment Project — Healthcare Management Backend using Django Microservices  
Designed for demonstrating **system design principles**, **SOLID practices**, and **modern microservice architecture**.
