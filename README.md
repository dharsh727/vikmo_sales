# Vikmo Sales

Vikmo Sales is a Django REST API for managing products, dealers, orders, and inventory in a sales and stock tracking workflow.

## Features

- Manage product catalog data with SKU, pricing, and descriptions
- Maintain dealer records with contact and business details
- Create and track orders with generated order numbers and status updates
- Store order line items and calculate line totals automatically
- Track inventory quantity for each product
- Expose REST endpoints for product, dealer, order, and inventory operations

## Tech Stack

- Python
- Django 4.2
- Django REST Framework 3.14
- SQLite

## Project Structure

- `inventory/` contains models, serializers, views, routes, and tests
- `vikmo_project/` contains Django project settings and root URLs
- `manage.py` is the Django management entry point

## API Endpoints

Base URL: `/api/`

- `GET /api/` API status and endpoint index
- `GET, POST /api/products/`
- `GET, PUT, PATCH, DELETE /api/products/<id>/`
- `GET, POST /api/dealers/`
- `GET, PUT, PATCH, DELETE /api/dealers/<id>/`
- `GET, POST /api/orders/`
- `GET, PUT, PATCH, DELETE /api/orders/<id>/`
- `POST /api/orders/<id>/confirm/`
- `POST /api/orders/<id>/deliver/`
- `GET, POST /api/inventory/`
- `PUT, PATCH /api/inventory/<product_id>/`

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Start the development server:

```bash
python manage.py runserver
```

## Run Tests

```bash
python manage.py test
```

## Resume-Friendly Summary

Built a Django REST API for sales and inventory management with product, dealer, order, and stock tracking modules, including order status workflows and automated inventory operations.
