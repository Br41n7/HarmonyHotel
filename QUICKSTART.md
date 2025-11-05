# Quick Start Guide - Hotel Management System

Get up and running in 5 minutes!

## Prerequisites

- Python 3.11+
- pip
- Git

## Installation

### 1. Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd hotel_management

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env` with your settings (minimum required):

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### 3. Initialize Database

```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
# Follow prompts to create admin account

# Load sample data (optional)
python manage.py loaddata sample_data.json
```

### 4. Run Development Server

```bash
python manage.py runserver
```

Visit: http://localhost:8000

## First Steps

### 1. Access Admin Panel

- URL: http://localhost:8000/admin
- Login with superuser credentials
- Add room categories and rooms

### 2. Create Room Categories

1. Go to Admin → Room Categories → Add
2. Fill in:
   - Name: "Deluxe Suite"
   - Base Price: 250
   - Max Occupancy: 4
   - Amenities: "WiFi, TV, Mini Bar, Room Service"
3. Save

### 3. Create Rooms

1. Go to Admin → Rooms → Add
2. Fill in:
   - Room Number: "101"
   - Category: Select created category
   - Floor: 1
   - Status: Available
3. Save

### 4. Test the System

1. **Register a User**
   - Go to: http://localhost:8000/accounts/register/
   - Fill in registration form
   - Login

2. **Browse Rooms**
   - Go to: http://localhost:8000/rooms/
   - View available rooms

3. **Make a Booking**
   - Click on a room
   - Click "Book Now"
   - Fill in booking details
   - Submit

4. **View Dashboard**
   - Go to: http://localhost:8000/dashboard/
   - See your bookings and statistics

## API Testing

### Get API Token

```bash
curl -X POST http://localhost:8000/api/v1/accounts/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "your-email@example.com",
    "password": "your-password"
  }'
```

### List Rooms

```bash
curl http://localhost:8000/api/v1/rooms/rooms/ \
  -H "Authorization: Token your-token-here"
```

### Create Booking

```bash
curl -X POST http://localhost:8000/api/v1/bookings/bookings/ \
  -H "Authorization: Token your-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "room_id": 1,
    "check_in_date": "2024-02-01",
    "check_out_date": "2024-02-05",
    "num_guests": 2
  }'
```

## Payment Testing

### Setup Paystack Test Keys

1. Sign up at https://paystack.com
2. Get test keys from dashboard
3. Add to `.env`:

```env
PAYSTACK_SECRET_KEY=sk_test_xxxxx
PAYSTACK_PUBLIC_KEY=pk_test_xxxxx
```

### Test Payment Flow

1. Create a booking
2. Click "Pay Now"
3. Use Paystack test card:
   - Card: 4084084084084081
   - CVV: 408
   - Expiry: Any future date
   - PIN: 0000
   - OTP: 123456

## Common Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Start shell
python manage.py shell

# Clear cache
python manage.py shell
>>> from django.core.cache import cache
>>> cache.clear()
```

## Project Structure

```
hotel_management/
├── accounts/          # User authentication
├── bookings/         # Booking management
├── config/           # Project settings
├── dashboard/        # User dashboard
├── payments/         # Payment processing
├── rooms/            # Room management
├── static/           # CSS, JS, images
├── templates/        # HTML templates
├── manage.py         # Django CLI
└── requirements.txt  # Dependencies
```

## Troubleshooting

### Port Already in Use

```bash
# Use different port
python manage.py runserver 8001
```

### Database Locked (SQLite)

```bash
# Stop all Django processes
# Delete db.sqlite3
# Run migrations again
python manage.py migrate
```

### Static Files Not Loading

```bash
python manage.py collectstatic --clear
python manage.py collectstatic
```

### Module Not Found

```bash
pip install -r requirements.txt
```

## Next Steps

1. **Customize Settings**
   - Update site name in settings
   - Configure email backend
   - Set up Redis for caching

2. **Add Content**
   - Create room categories
   - Add rooms with images
   - Set up pricing

3. **Test Features**
   - User registration/login
   - Room booking
   - Payment processing
   - API endpoints

4. **Deploy**
   - Follow DEPLOYMENT_GUIDE.md
   - Deploy to Render
   - Configure production settings

## Resources

- **Full Documentation**: README.md
- **API Documentation**: API_DOCUMENTATION.md
- **Deployment Guide**: DEPLOYMENT_GUIDE.md
- **Django Docs**: https://docs.djangoproject.com
- **DRF Docs**: https://www.django-rest-framework.org

## Support

- GitHub Issues: https://github.com/br41n7/HotelMS/issues
- Email: support@hotel.com

## License

MIT License - See LICENSE file

---

**Happy Coding! 🚀**
