# Corporate IS - Lab 1

Django + PostgreSQL (in Docker) project with a first app, "employees", managed through the Django admin panel.

## Stack

- Python 3, Django 5.2
- PostgreSQL 16 in Docker Compose
- python-dotenv for settings

## How to run

1. Clone the repository and go into the folder:

        git clone https://github.com/Soofthearted/corporate-is-lab1.git
        cd corporate-is-lab1

2. Create and activate a virtual environment (Windows PowerShell):

        python -m venv venv
        venv\Scripts\Activate.ps1

3. Install the dependencies:

        pip install -r requirements.txt

4. Create a file named `.env` in the project root with this content:

        POSTGRES_DB=corporate_is
        POSTGRES_USER=corporate_is
        POSTGRES_PASSWORD=corporate_is_password
        POSTGRES_HOST=localhost
        POSTGRES_PORT=5433

5. Start the database (Docker Desktop must be running):

        docker compose up -d

6. Apply migrations and create an admin user:

        python manage.py migrate
        python manage.py createsuperuser

7. Start the server and open http://127.0.0.1:8000/admin/ :

        python manage.py runserver

## Project idea: Store Inventory System

A small information system for a retail store. It keeps track of what is in stock and who handled it.

Main data:

- Employee - store staff (already implemented in this lab)
- Category - groups of products (for example drinks, snacks)
- Supplier - companies that deliver products
- Product - name, price, category, supplier, quantity in stock
- StockMovement - each delivery or sale, with date, quantity and the employee who recorded it

Planned features: manage all data through the admin panel, then expose it as an API with Django REST Framework and add a React interface.

## REST API (Lab 2)



The project now has a Department model linked to Employee and a REST API built with Django REST Framework.



Start the server (see "How to run" above), then open these addresses in a browser:



- http://127.0.0.1:8000/api/employees/

- http://127.0.0.1:8000/api/departments/

- http://127.0.0.1:8000/api/employees/1/ (one employee by id)



Supported requests: GET (read), POST (create), PATCH (partial update), DELETE (remove).



Example requests (Windows PowerShell):



        # list employees

        Invoke-RestMethod http://127.0.0.1:8000/api/employees/



        # create an employee

        Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/employees/ -ContentType "application/json" -Body '{"full_name": "Ivanova Anna", "position": "Manager", "hired_at": "2026-09-15", "department": 1}'



        # update a position

        Invoke-RestMethod -Method Patch -Uri http://127.0.0.1:8000/api/employees/1/ -ContentType "application/json" -Body '{"position": "Senior Manager"}'



        # delete an employee

        Invoke-RestMethod -Method Delete -Uri http://127.0.0.1:8000/api/employees/2/

        ## Why the database had to be recreated

        The database had to be recreated because the custom user model was added after the database already existed with Django's default auth_user table.
        Since applied migrations can't be reordered, the only safe fix in a learning project is to delete the database and run all migrations again from scratch.

        ## N+1 в /api/employees/



До исправления: 17 SQL-запросов (13 похожих, 13 дубликатов).

После select_related("department"): 4 запроса.

## Running in Docker

1. Copy the example settings and fill in SECRET_KEY and the passwords:

        copy .env.example .env

2. Build and start everything:

        docker compose up -d --build
        docker compose exec web python manage.py migrate
        docker compose exec web python manage.py createsuperuser

Site: http://localhost:8000/, admin panel: http://localhost:8000/admin/

For development on the host (IDE, pre-commit):

        python -m venv venv
        venv\Scripts\Activate.ps1
        pip install -r requirements/dev.txt
        pre-commit install

Branches: `main` - releases, `develop` - development, tasks - `feature/*` from `develop`.
## Promo codes and cancelled orders
Right now cancelling an order does not return the promo code use, and I think this is not right for the business. A cancelled order means the customer never received the goods, so the company never actually gave the discount. With a limit like 2 uses, one cancelled order would block a real customer from using the code. A better rule would be to decrease used_count when an order is cancelled, which would be a small change in change_status().

## Tests and coverage

Run all tests (fast settings with a quick password hasher):

        docker compose exec web python manage.py test --settings=config.settings.test

Run the tests with coverage and show the report:

        docker compose exec web coverage run manage.py test --settings=config.settings.test
        docker compose exec web coverage report

Current result: 31 tests, all passing, in about 0.8 seconds. Test coverage: 86%.
The least covered parts are the seed_catalog command and some error branches in the cart views.

## REST API

- Get a token: POST /api/auth/token/ with username and password (the access token lives 15 minutes, refresh with /api/auth/token/refresh/)
- Cart: /api/cart/, /api/cart/items/
- Orders: /api/orders/ (list, create), /api/orders/<id>/cancel/, /api/orders/<id>/status/ (managers only)
- Catalog: /api/catalog/products/, /api/catalog/categories/ (open to everyone)
- Everything else requires a login. The employees API needs the view_employee permission.
