# Hotel Management System

A comprehensive, production-ready hotel management system built with Django, featuring room booking, payment processing with Paystack, and a RESTful API.

## Features

### Core Functionality
- **User Authentication & Authorization**
  - Custom user model with role-based access (Guest, Staff, Admin)
  - Secure registration and login
  - Profile management with avatar upload
  - Password reset functionality

- **Room Management**
  - Multiple room categories with customizable amenities
  - Room availability checking
  - Image gallery for each room
  - Real-time availability status
  - Advanced filtering and search

- **Booking System**
  - Easy-to-use booking interface
  - Date validation and conflict checking
  - Booking history and status tracking
  - Cancellation with policy enforcement
  - Special requests handling

- **Payment Integration**
  - Paystack payment gateway integration
  - Secure payment processing
  - Payment verification and webhooks
  - Transaction history
  - Refund management

- **Dashboard**
  - User dashboard with booking overview
  - Staff/Admin dashboard with analytics
  - Revenue tracking
  - Occupancy statistics

- **RESTful API**
  - Token-based authentication
  - Complete CRUD operations
  - API documentation with Swagger/ReDoc
  - Rate limiting and throttling
  - Filtering and pagination

### Security Features
- CSRF protection
- SQL injection prevention
- XSS protection
- Secure password hashing
- Rate limiting
- HTTPS enforcement in production
- Security headers (HSTS, X-Frame-Options, etc.)

### Performance Optimization
- Redis caching
- Database query optimization with select_related and prefetch_related
- Static file compression with WhiteNoise
- Database connection pooling
- Indexed database fields

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: PostgreSQL (Production) / SQLite (Development)
- **Cache**: Redis
- **API**: Django REST Framework
- **Payment**: Paystack API
- **Frontend**: Bootstrap 5, jQuery, AJAX
- **Server**: Gunicorn
- **Static Files**: WhiteNoise

## Installation

### Prerequisites
- Python 3.11+
- PostgreSQL (for production)
- Redis (for caching)

### Local Development Setup

1. **Clone the repository**
```bash
git clone https://github.com/br41n7/HarmonyHotel.git
cd HarmonyHotel
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Environment Configuration**
Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite for development)
DATABASE_URL=sqlite:///db.sqlite3

# Paystack
PAYSTACK_SECRET_KEY=your-paystack-secret-key
PAYSTACK_PUBLIC_KEY=your-paystack-public-key

# Email (optional for development)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Redis (optional for development)
REDIS_URL=redis://localhost:6379/1
```

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Collect static files**
```bash
python manage.py collectstatic
```

8. **Run development server**
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## Deployment to Render

### Prerequisites
- Render account
- GitHub repository
- Paystack account

### Steps

1. **Push code to GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-github-repo-url>
git push -u origin main
```

2. **Create Render Account**
- Sign up at [render.com](https://render.com)

3. **Create PostgreSQL Database**
- Go to Render Dashboard
- Click "New +" → "PostgreSQL"
- Name: `hotel-db`
- Plan: Free
- Create Database

4. **Create Redis Instance**
- Click "New +" → "Redis"
- Name: `hotel-redis`
- Plan: Free
- Create Redis

5. **Create Web Service**
- Click "New +" → "Web Service"
- Connect your GitHub repository
- Configure:
  - Name: `hotel-management-system`
  - Environment: `Python 3`
  - Build Command: `./build.sh`
  - Start Command: `gunicorn config.wsgi:application`

6. **Environment Variables**
Add the following environment variables in Render:
```
SECRET_KEY=<generate-random-secret-key>
DEBUG=False
ALLOWED_HOSTS=<your-render-url>.onrender.com
DATABASE_URL=<from-postgresql-service>
REDIS_URL=<from-redis-service>
PAYSTACK_SECRET_KEY=<your-paystack-secret-key>
PAYSTACK_PUBLIC_KEY=<your-paystack-public-key>
PYTHON_VERSION=3.11.0
```

7. **Deploy**
- Click "Create Web Service"
- Render will automatically deploy your application

8. **Access Application**
- Your app will be available at: `https://<your-app-name>.onrender.com`
- Admin panel: `https://<your-app-name>.onrender.com/admin`
- API docs: `https://<your-app-name>.onrender.com/api/docs/`

## API Documentation

### Authentication

**Register**
```http
POST /api/v1/accounts/users/
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "password": "securepassword",
  "password_confirm": "securepassword"
}
```

**Login**
```http
POST /api/v1/accounts/users/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}

Response:
{
  "token": "your-auth-token",
  "user": {...}
}
```

### Rooms

**List Rooms**
```http
GET /api/v1/rooms/rooms/
Authorization: Token your-auth-token
```

**Get Room Details**
```http
GET /api/v1/rooms/rooms/{id}/
Authorization: Token your-auth-token
```

**Check Availability**
```http
GET /api/v1/rooms/rooms/{id}/availability/?check_in=2024-01-01&check_out=2024-01-05
Authorization: Token your-auth-token
```

### Bookings

**Create Booking**
```http
POST /api/v1/bookings/bookings/
Authorization: Token your-auth-token
Content-Type: application/json

{
  "room_id": 1,
  "check_in_date": "2024-01-01",
  "check_out_date": "2024-01-05",
  "num_guests": 2,
  "special_requests": "Late check-in"
}
```

**List My Bookings**
```http
GET /api/v1/bookings/bookings/
Authorization: Token your-auth-token
```

**Cancel Booking**
```http
POST /api/v1/bookings/bookings/{id}/cancel/
Authorization: Token your-auth-token
```

### Payments

**List Payments**
```http
GET /api/v1/payments/payments/
Authorization: Token your-auth-token
```

**Verify Payment**
```http
POST /api/v1/payments/payments/{id}/verify/
Authorization: Token your-auth-token
```

For complete API documentation, visit `/api/docs/` or `/api/redoc/` after deployment.

## Project Structure

```
hotel_management/
├── accounts/           # User authentication and profiles
├── bookings/          # Booking management
├── config/            # Project settings
├── dashboard/         # User dashboard
├── payments/          # Payment processing
├── rooms/             # Room management
├── static/            # Static files (CSS, JS, images)
├── templates/         # HTML templates
├── media/             # User uploaded files
├── requirements.txt   # Python dependencies
├── manage.py         # Django management script
├── build.sh          # Build script for deployment
├── render.yaml       # Render configuration
└── README.md         # This file
```

## Configuration

### Settings

Key settings in `config/settings.py`:

- **Database**: Configured via `DATABASE_URL` environment variable
- **Cache**: Redis cache for sessions and data
- **Static Files**: Served via WhiteNoise
- **Security**: HTTPS, HSTS, secure cookies in production
- **API**: Token authentication, rate limiting, pagination

### Paystack Configuration

1. Sign up at [paystack.com](https://paystack.com)
2. Get your API keys from the dashboard
3. Add keys to environment variables:
   - `PAYSTACK_SECRET_KEY`
   - `PAYSTACK_PUBLIC_KEY`

### Email Configuration

For production email:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Testing

Run tests:
```bash
python manage.py test
```

Run with coverage:
```bash
coverage run --source='.' manage.py test
coverage report
```

## Maintenance

### Database Backup
```bash
python manage.py dumpdata > backup.json
```

### Database Restore
```bash
python manage.py loaddata backup.json
```

### Clear Cache
```bash
python manage.py shell
>>> from django.core.cache import cache
>>> cache.clear()
```

## Troubleshooting

### Common Issues

1. **Static files not loading**
   - Run `python manage.py collectstatic`
   - Check `STATIC_ROOT` and `STATIC_URL` settings

2. **Database connection errors**
   - Verify `DATABASE_URL` is correct
   - Check PostgreSQL is running

3. **Payment not working**
   - Verify Paystack keys are correct
   - Check webhook URL is configured in Paystack dashboard

4. **Redis connection errors**
   - Verify Redis is running
   - Check `REDIS_URL` is correct

## Security Considerations

- Never commit `.env` file or sensitive data
- Use strong `SECRET_KEY` in production
- Enable HTTPS in production
- Regularly update dependencies
- Monitor logs for suspicious activity
- Implement rate limiting on sensitive endpoints

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Create an issue on GitHub
- Email: iyanuolalegan1@gmail.com

## Credits

Developed by @br41n7

## Changelog

### Version 1.0.0 (2025)
- Initial release
- User authentication and authorization
- Room management
- Booking system
- Paystack payment integration
- RESTful API
- Admin dashboard
- Production deployment configuration
# HarmonyHotel
