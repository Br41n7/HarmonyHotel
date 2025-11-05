# Installation & Setup Guide

## Quick Installation

### 1. Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Git
- PostgreSQL (for production) or SQLite (for development)
- Redis (optional, for caching)

### 2. Clone or Download

If you have the project files:
```bash
cd hotel_management
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages including:
- Django 4.2.7
- Django REST Framework
- PostgreSQL adapter
- Redis client
- Paystack integration
- And more...

### 5. Configure Environment

Create `.env` file from template:
```bash
cp .env.example .env
```

Edit `.env` with your settings:
```env
SECRET_KEY=your-secret-key-here-change-this
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# For development, SQLite is fine
DATABASE_URL=sqlite:///db.sqlite3

# Optional: Add Paystack keys for payment testing
PAYSTACK_SECRET_KEY=sk_test_your_key
PAYSTACK_PUBLIC_KEY=pk_test_your_key
```

**Generate SECRET_KEY:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 6. Initialize Database

```bash
# Create database tables
python manage.py migrate

# Create admin user
python manage.py createsuperuser
# Enter email, username, and password when prompted
```

### 7. Create Static Files Directory

```bash
python manage.py collectstatic --noinput
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Visit: **http://localhost:8000**

### 9. Access Admin Panel

Visit: **http://localhost:8000/admin**

Login with the superuser credentials you created.

## Initial Setup

### Add Room Categories

1. Go to Admin Panel → Room Categories → Add
2. Create categories like:
   - **Standard Room** - $100/night, 2 guests
   - **Deluxe Room** - $200/night, 3 guests
   - **Suite** - $350/night, 4 guests

### Add Rooms

1. Go to Admin Panel → Rooms → Add
2. Create rooms:
   - Room 101 - Standard Room - Floor 1
   - Room 201 - Deluxe Room - Floor 2
   - Room 301 - Suite - Floor 3

### Test the System

1. **Register a new user**: http://localhost:8000/accounts/register/
2. **Browse rooms**: http://localhost:8000/rooms/
3. **Make a booking**: Click on a room and book
4. **View dashboard**: http://localhost:8000/dashboard/

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Errors
```bash
# Delete database and start fresh
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear
python manage.py collectstatic
```

## Next Steps

- Read [QUICKSTART.md](QUICKSTART.md) for detailed usage
- Check [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API reference
- See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for production deployment

## Support

- Documentation: See README.md
- Issues: GitHub Issues
- Email: support@hotel.com

---

**Installation complete! 🎉**