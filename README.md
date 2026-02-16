# ecommerce-api-part2

eCommerce API – Part 2 (Django + DRF)
Project Overview

This project is a Django REST Framework (DRF) API that allows vendors to create and manage stores and products, while buyers and vendors can retrieve store and product information.

The system enforces authentication and permission checks before allowing users to modify any resources.

This project was developed as part of a Django eCommerce API assignment.

Features Implemented

Vendors can create stores

Vendors can add products to their own stores

Buyers and vendors can retrieve stores per vendor

Buyers and vendors can retrieve products per store

Vendors can retrieve reviews

Authentication required before editing resources

Owner-based permissions enforced

Sequence diagram included

Technologies Used

Python 3

Django

Django REST Framework

SQLite

Basic Authentication

Session Authentication

Setup Instructions
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/ecommerce-api-part2.git
cd ecommerce-api-part2

2. Create and activate a virtual environment

Mac/Linux:

python -m venv .venv
source .venv/bin/activate


Windows:

python -m venv .venv
.venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Apply database migrations
python manage.py makemigrations
python manage.py migrate

5. Create a superuser
python manage.py createsuperuser

6. Run the development server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/

API Endpoints

Base URL:

http://127.0.0.1:8000/api/

Stores

GET /api/stores/ → List all stores

GET /api/stores/?vendor=1 → Retrieve stores for vendor with ID 1

POST /api/stores/ → Create store (Authentication required)

PUT /api/stores/{id}/ → Update store (Owner only)

DELETE /api/stores/{id}/ → Delete store (Owner only)

Products

GET /api/products/ → List all products

GET /api/products/?store=1 → Retrieve products under store 1

POST /api/products/ → Add product (Vendor must own the store)

PUT /api/products/{id}/ → Update product (Owner only)

DELETE /api/products/{id}/ → Delete product (Owner only)

Reviews

GET /api/reviews/

GET /api/reviews/?product=1

Authentication

This project uses:

Basic Authentication

Session Authentication

Authentication is required for:

Creating stores

Updating stores

Deleting stores

Adding products

Updating products

Deleting products

If authentication fails → 401 Unauthorized
If permission fails → 403 Forbidden

Permission Rules

Only authenticated users can modify resources.

Vendors can only manage their own stores.

Vendors can only add products to their own stores.

Read-only access is allowed for all users.

Sequence Diagram (SSD)

The system sequence diagram showing how a vendor creates a store via the API is included in:

The diagram illustrates:

Client request

Authentication process

Permission validation

Database interaction

Successful response (201 Created)

Alternative flows (401 Unauthorized / 403 Forbidden)