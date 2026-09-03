Live Link : https://dineflow.pythonanywhere.com/

# 🍽️ DineFlow: Restaurant Management System

[![Django](https://img.shields.io/badge/Django-5.1-092E20?style=flat&logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

## 1. Project Title
**DineFlow**: An End-to-End Restaurant Management & Online Ordering System.

## 2. Project Overview
DineFlow is a comprehensive web-based restaurant management system built with Django. It provides a seamless experience for customers to browse menus, place orders, and book tables, while giving restaurant staff and administrators powerful tools to manage operations, track orders, process payments, and gather insights through a centralized dashboard.

> **Note on AI & Recruitment Features**: The prompt template requested numerous AI and Recruitment-specific sections. In accordance with the instruction to *not invent features* and *reflect the current implementation*, these sections have been adapted to the restaurant domain or marked as **[Planned - Future Enhancement]** for the upcoming Restaurant HR & Smart Recommendation modules.

## 3. Problem Statement
Traditional restaurants often rely on fragmented systems for ordering, reservations, and inventory. This leads to operational inefficiencies, delayed service, lost reservations, and a poor customer experience. Furthermore, hiring staff in the restaurant industry is often disorganized and lacks automated screening.

## 4. Solution
DineFlow provides a unified platform that integrates menu browsing, cart management, secure payments, order tracking, and table reservations into a single cohesive system. 

## 5. Project Objectives
- Digitize the restaurant menu with rich media and categories.
- Enable real-time online ordering and cart management.
- Provide a robust table reservation system.
- Streamline kitchen and staff operations via a central dashboard.
- Establish a scalable architecture ready for AI-driven recommendations and staff recruitment modules.

## 6. Key Features
- **Menu Management**: Categorized food items with pricing, calories, and dietary flags (vegetarian, spicy).
- **Cart & Checkout**: Session-based and user-linked shopping carts.
- **Order Tracking**: Real-time status updates for kitchen and customers.
- **Reservations**: Calendar-based table booking system.
- **Reviews**: Customer feedback and rating system for menu items.
- **Admin Dashboard**: Comprehensive analytics and operational controls.

## 7. User Roles
- **Customer**: Browses menu, places orders, books tables, and leaves reviews.
- **Staff / Admin**: Manages incoming orders, confirms reservations, updates menu items, and views sales analytics.
- **Recruiter (HR)**: **[Planned]** Will manage restaurant staff hiring.
- **Candidate**: **[Planned]** Will apply for restaurant roles (Chef, Server, etc.).

## 8. Complete Workflow
1. Customer visits the site and browses the Menu.
2. Customer adds items to the Cart or creates a Table Reservation.
3. Customer proceeds to Checkout and makes a Payment.
4. Staff receives the Order/Reservation on the Dashboard.
5. Kitchen prepares the food; Staff updates order status.
6. Customer tracks the order and eventually leaves a Review.

```mermaid
graph LR
    A[Customer] -->|Browses| B(Menu)
    A -->|Books| C(Reservation)
    B -->|Adds to| D[Cart]
    D -->|Checkout| E[Order]
    E -->|Processed by| F[Staff Dashboard]
    F -->|Updates| E
```

## 9. System Architecture
DineFlow follows a traditional MVC (Model-View-Template in Django) architecture, augmented with Django REST Framework for API endpoints. It utilizes a relational database (SQLite for dev, PostgreSQL for production), Redis for caching/Celery task queues, and handles media uploads securely.

## 10. AI Workflow
**[Planned - Future Enhancement]**
The upcoming AI workflow will include personalized dish recommendations based on past orders, and an automated HR system for screening restaurant staff applications.

## 11. Module-wise Explanation

### Accounts Module
- **Purpose**: User authentication and profile management.
- **Processing**: Custom User model extending AbstractUser.

### Menu Module
- **Purpose**: Display food categories and items.
- **Processing**: Calculates average ratings and manages dietary flags.

### Cart & Orders Module
- **Purpose**: Shopping cart logic and order processing.
- **Processing**: Transforms cart items into permanent Order lines, handles status transitions (Pending -> Preparing -> Delivered).

### Reservations Module
- **Purpose**: Table bookings.
- **Processing**: Validates date/time availability and party size.

### Dashboard Module
- **Purpose**: Operational analytics.
- **Processing**: Aggregates sales data, recent orders, and reservation metrics.

## 12. Folder Structure
```text
restro/
├── accounts/         # User models and auth views
├── cart/             # Shopping cart logic
├── core/             # Static pages and base templates
├── dashboard/        # Admin and staff analytics
├── menu/             # Categories and food items
├── orders/           # Order placement and tracking
├── payments/         # Payment gateway integration
├── reservations/     # Table booking system
├── reviews/          # Customer feedback
├── restaurant_management/ # Core Django settings & URLs
└── templates/        # HTML Templates
```

## 13. Database Design
The relational schema revolves around the Custom `User`, interacting with `MenuItem` (via `Order` and `Review`) and `Reservation`. 

## 14. Technologies Used
- **Backend**: Python 3, Django 5.1
- **API**: Django REST Framework
- **Database**: SQLite (Dev) / PostgreSQL (Prod)
- **Asynchronous Tasks**: Celery & Redis
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5)

## 15. Libraries & APIs Used
- `Pillow` for Image processing
- `ReportLab` for PDF generation (Receipts)
- `django-cors-headers` for API CORS
- `django-filters` for advanced REST filtering

## 16. Installation Guide
Ensure Python 3.10+ and pip are installed on your system.

## 17. Environment Variables
Create a `.env` file in the root directory:
```env
SECRET_KEY=your_secret_key
DEBUG=True
DATABASE_ENGINE=sqlite3
```

## 18. Project Setup Instructions
```bash
git clone <repository-url>
cd restro
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
```

## 19. Running the Project
```bash
python manage.py createsuperuser
python manage.py runserver
```
Visit `http://localhost:8000` to view the application.

## 20. Screenshots
> *(Placeholders - Add images to `/docs/images/` and update links)*
- `[Home Page Screenshot]`
- `[Menu Browsing Screenshot]`
- `[Staff Dashboard Screenshot]`

## 21. API Integration Details
Django REST framework is configured for future mobile app integration, providing token-based auth and paginated JSON responses for Menu Items and Orders.

---

## 🤖 Future AI & Recruitment Features (Planned)
*As per the requested documentation structure, the following features are planned for the upcoming **DineFlow HR & Smart Restaurant Extension**:*

### 22. AI Features
**[Planned]** Machine learning integration for inventory prediction and candidate screening.

### 23. Resume Parsing Workflow
**[Planned]** For hiring restaurant staff (Chefs, Managers). Will extract skills (e.g., "Culinary Arts", "Inventory Management") from uploaded PDFs.

### 24. Job Description Analysis Workflow
**[Planned]** Restaurant Managers can input requirements, and the system will extract key competencies.

### 25. AI Resume Analysis
**[Planned]** Matching Chef/Server resumes against required restaurant experience.

### 26. AI Resume Recommendation
**[Planned]** Suggesting candidates to the manager based on historical hiring success.

### 27. AI Resume Builder
**[Planned]** A tool for entry-level staff to create standardized hospitality resumes.

### 28. AI Voice Assistant
**[Planned]** Voice-activated order taking for drive-thrus or front-of-house kiosks.

### 29. Resume vs Job Description Matching
**[Planned]** NLP-based similarity scoring for applicant qualifications.

### 30. Recruiter AI Dashboard
**[Planned]** HR view for restaurant chains to manage applications.

### 31. Candidate AI Dashboard
**[Planned]** Applicant portal to track application status at the restaurant.

### 32. Candidate Ranking System
**[Planned]** Sorting applicants by experience years and relevant certifications.

### 33. AI Recommendation Engine
**[Planned]** Suggesting add-on food items to customers (e.g., "Customers who bought Pizza also bought Garlic Bread").

### 34. Explainable AI Scoring Logic
**[Planned]** Providing transparency on why a specific menu item or job candidate was recommended.

---

## 35. Database Models
- `User`: Custom user with roles.
- `Category` & `MenuItem`: Menu hierarchy.
- `Order` & `OrderItem`: Transactional data.
- `Reservation`: Table bookings with date/time.

## 36. Security Features
- CSRF protection on all forms.
- XSS filtering enabled.
- Password hashing using Django's default PBKDF2.

## 37. Future Enhancements
- Real-time WebSockets for kitchen order screens.
- AI-based inventory forecasting.
- The comprehensive HR module detailed in sections 22-34.

## 38. Challenges Faced
- Designing a cart system that seamlessly transitions for guest users to authenticated users.
- Handling race conditions during high-traffic table reservation periods.

## 39. Project Outcomes
A robust, scalable Django application capable of handling end-to-end restaurant operations for single or multi-branch establishments.

## 40. Learning Outcomes
- Advanced Django ORM optimization.
- Integration of Celery for background tasks.
- Structuring a monolithic application for future microservice extraction.

## 41. Deployment Readiness
The project is configured for Gunicorn and PostgreSQL, with static files ready for collection via `collectstatic`.

## 42. Testing Strategy
Includes unit tests utilizing `pytest` and `factory_boy` for model and view verification.

## 43. Performance Optimizations
- Implemented `select_related` and `prefetch_related` in menu and order queries to prevent N+1 query issues.
- Redis caching for frequently accessed menu categories.

## 44. License
This project is licensed under the MIT License - see the LICENSE file for details.

## 45. Author Information
Developed by the KAMRAN
