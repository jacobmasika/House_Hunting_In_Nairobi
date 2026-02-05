# TRHC Portal - House Hunting in Kahawa

A digital marketplace for verified housing along the Thika Road Corridor, eliminating broker fatigue and viewing fee scams.

## Features

- **Verified Listings**: Admin-verified properties with physical checks.
- **Regional Specialization**: Hubs from Roysambu to Juja, focusing on Kahawa areas.
- **Search & Filter**: Real-time search by location, type, price, etc.
- **Trust Engine**: User reviews and noise level indicators.
- **Commute Dashboard**: Estimated travel times to CBD.

## Tech Stack

- Backend: Django with Django REST Framework
- Frontend: HTML5, CSS3, JavaScript (AJAX)
- Database: SQLite (development)

## Setup

1. Clone or navigate to the project directory.
2. Create virtual environment: `python -m venv .venv`
3. Activate: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Populate sample data: `python manage.py populate_db`
7. Run server: `python manage.py runserver`

## Usage

- Visit `http://127.0.0.1:8000/` for the home page.
- Use the search bar for AJAX-powered property search.
- API endpoints at `/api/properties/` and `/api/reviews/`.
- Admin panel at `/admin/` (create superuser first).

## Testing

Run tests: `python manage.py test`

## Future Enhancements

- User authentication and profiles.
- Map integration for locations.
- Virtual tours.
- Secure landlord contact gateway.