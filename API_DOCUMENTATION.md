# Hotel Management System - API Documentation

## Overview

The Hotel Management System provides a comprehensive RESTful API for managing hotel operations including user authentication, room management, bookings, and payments.

## Base URL

- **Development**: `http://localhost:8000/api/v1/`
- **Production**: `https://your-app.onrender.com/api/v1/`

## Authentication

The API uses Token-based authentication. Include the token in the Authorization header:

```
Authorization: Token your-auth-token-here
```

## Rate Limiting

- **Anonymous users**: 100 requests per hour
- **Authenticated users**: 1000 requests per hour

## Response Format

All responses are in JSON format.

### Success Response
```json
{
  "id": 1,
  "field": "value",
  ...
}
```

### Error Response
```json
{
  "error": "Error message",
  "details": {...}
}
```

## Endpoints

### 1. Authentication

#### Register User
```http
POST /accounts/users/
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "password": "securepassword123",
  "password_confirm": "securepassword123"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "user_type": "guest",
  "is_verified": false,
  "profile": {...},
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Login
```http
POST /accounts/users/login/
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "johndoe",
    "first_name": "John",
    "last_name": "Doe",
    "user_type": "guest"
  }
}
```

#### Logout
```http
POST /accounts/users/logout/
Authorization: Token your-auth-token
```

**Response:** `200 OK`
```json
{
  "message": "Logged out successfully"
}
```

#### Get Current User
```http
GET /accounts/users/me/
Authorization: Token your-auth-token
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "user_type": "guest",
  "profile": {
    "avatar": "http://example.com/media/avatars/avatar.jpg",
    "bio": "Travel enthusiast",
    "address": "123 Main St",
    "city": "New York",
    "state": "NY",
    "country": "USA"
  }
}
```

#### Update Profile
```http
PUT /accounts/users/update_profile/
Authorization: Token your-auth-token
```

**Request Body:**
```json
{
  "bio": "Updated bio",
  "city": "Los Angeles",
  "state": "CA"
}
```

### 2. Room Categories

#### List Room Categories
```http
GET /rooms/categories/
```

**Query Parameters:**
- `search`: Search by name or description
- `ordering`: Order by field (e.g., `name`, `-base_price`)

**Response:** `200 OK`
```json
{
  "count": 10,
  "next": "http://api.example.com/rooms/categories/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Deluxe Suite",
      "slug": "deluxe-suite",
      "description": "Spacious suite with city view",
      "base_price": "250.00",
      "max_occupancy": 4,
      "image": "http://example.com/media/categories/deluxe.jpg",
      "amenities": "WiFi, TV, Mini Bar, Room Service",
      "amenities_list": ["WiFi", "TV", "Mini Bar", "Room Service"],
      "is_active": true
    }
  ]
}
```

#### Get Room Category
```http
GET /rooms/categories/{id}/
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Deluxe Suite",
  "slug": "deluxe-suite",
  "description": "Spacious suite with city view",
  "base_price": "250.00",
  "max_occupancy": 4,
  "image": "http://example.com/media/categories/deluxe.jpg",
  "amenities": "WiFi, TV, Mini Bar, Room Service",
  "amenities_list": ["WiFi", "TV", "Mini Bar", "Room Service"],
  "is_active": true
}
```

### 3. Rooms

#### List Rooms
```http
GET /rooms/rooms/
```

**Query Parameters:**
- `status`: Filter by status (available, occupied, maintenance, reserved)
- `category`: Filter by category ID
- `floor`: Filter by floor number
- `search`: Search by room number or description
- `ordering`: Order by field (e.g., `room_number`, `-created_at`)

**Response:** `200 OK`
```json
{
  "count": 50,
  "next": "http://api.example.com/rooms/rooms/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "room_number": "101",
      "category": {
        "id": 1,
        "name": "Deluxe Suite",
        "base_price": "250.00"
      },
      "floor": 1,
      "status": "available",
      "description": "Corner room with balcony",
      "is_active": true,
      "images": [
        {
          "id": 1,
          "image": "http://example.com/media/rooms/101_1.jpg",
          "caption": "Bedroom",
          "is_primary": true
        }
      ],
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Get Room Details
```http
GET /rooms/rooms/{id}/
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "room_number": "101",
  "category": {
    "id": 1,
    "name": "Deluxe Suite",
    "slug": "deluxe-suite",
    "description": "Spacious suite with city view",
    "base_price": "250.00",
    "max_occupancy": 4,
    "amenities_list": ["WiFi", "TV", "Mini Bar"]
  },
  "floor": 1,
  "status": "available",
  "description": "Corner room with balcony",
  "is_active": true,
  "images": [
    {
      "id": 1,
      "image": "http://example.com/media/rooms/101_1.jpg",
      "caption": "Bedroom",
      "is_primary": true
    }
  ],
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Check Room Availability
```http
GET /rooms/rooms/{id}/availability/?check_in=2024-01-01&check_out=2024-01-05
```

**Query Parameters:**
- `check_in`: Check-in date (YYYY-MM-DD)
- `check_out`: Check-out date (YYYY-MM-DD)

**Response:** `200 OK`
```json
{
  "available": true,
  "room_number": "101",
  "price_per_night": "250.00",
  "check_in": "2024-01-01",
  "check_out": "2024-01-05"
}
```

### 4. Reviews

#### List Reviews
```http
GET /rooms/reviews/
```

**Query Parameters:**
- `room`: Filter by room ID
- `rating`: Filter by rating (1-5)
- `ordering`: Order by field (e.g., `-created_at`, `rating`)

**Response:** `200 OK`
```json
{
  "count": 25,
  "results": [
    {
      "id": 1,
      "room": 1,
      "user": 1,
      "user_name": "John Doe",
      "rating": 5,
      "comment": "Excellent stay! Highly recommended.",
      "is_approved": true,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Create Review
```http
POST /rooms/reviews/
Authorization: Token your-auth-token
```

**Request Body:**
```json
{
  "room": 1,
  "rating": 5,
  "comment": "Excellent stay! Highly recommended."
}
```

**Response:** `201 Created`

### 5. Bookings

#### List My Bookings
```http
GET /bookings/bookings/
Authorization: Token your-auth-token
```

**Query Parameters:**
- `status`: Filter by status (pending, confirmed, checked_in, checked_out, cancelled)
- `is_paid`: Filter by payment status (true/false)

**Response:** `200 OK`
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "booking_number": "BK202401011234ABCD",
      "user": 1,
      "room": {
        "id": 1,
        "room_number": "101",
        "category": {
          "name": "Deluxe Suite",
          "base_price": "250.00"
        }
      },
      "check_in_date": "2024-01-01",
      "check_out_date": "2024-01-05",
      "num_guests": 2,
      "total_price": "1000.00",
      "status": "confirmed",
      "special_requests": "Late check-in",
      "is_paid": true,
      "num_nights": 4,
      "guests": [],
      "history": [
        {
          "id": 1,
          "status": "pending",
          "notes": "Booking created",
          "changed_by": 1,
          "changed_by_name": "John Doe",
          "created_at": "2024-01-01T00:00:00Z"
        }
      ],
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Create Booking
```http
POST /bookings/bookings/
Authorization: Token your-auth-token
```

**Request Body:**
```json
{
  "room_id": 1,
  "check_in_date": "2024-01-01",
  "check_out_date": "2024-01-05",
  "num_guests": 2,
  "special_requests": "Late check-in please"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "booking_number": "BK202401011234ABCD",
  "room": {...},
  "check_in_date": "2024-01-01",
  "check_out_date": "2024-01-05",
  "num_guests": 2,
  "total_price": "1000.00",
  "status": "pending",
  "is_paid": false
}
```

#### Get Booking Details
```http
GET /bookings/bookings/{id}/
Authorization: Token your-auth-token
```

#### Cancel Booking
```http
POST /bookings/bookings/{id}/cancel/
Authorization: Token your-auth-token
```

**Response:** `200 OK`
```json
{
  "message": "Booking cancelled successfully"
}
```

### 6. Payments

#### List My Payments
```http
GET /payments/payments/
Authorization: Token your-auth-token
```

**Query Parameters:**
- `status`: Filter by status (pending, processing, success, failed, refunded)
- `payment_method`: Filter by method (paystack, cash, bank_transfer)

**Response:** `200 OK`
```json
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "reference": "PAY202401011234ABCD",
      "booking": {
        "id": 1,
        "booking_number": "BK202401011234ABCD",
        "room": {...}
      },
      "user": 1,
      "amount": "1000.00",
      "payment_method": "paystack",
      "status": "success",
      "paystack_reference": "ref_1234567890",
      "paid_at": "2024-01-01T12:00:00Z",
      "logs": [
        {
          "id": 1,
          "action": "initialize",
          "status": "success",
          "message": "Transaction initialized",
          "created_at": "2024-01-01T11:55:00Z"
        }
      ],
      "created_at": "2024-01-01T11:55:00Z",
      "updated_at": "2024-01-01T12:00:00Z"
    }
  ]
}
```

#### Get Payment Details
```http
GET /payments/payments/{id}/
Authorization: Token your-auth-token
```

#### Verify Payment
```http
POST /payments/payments/{id}/verify/
Authorization: Token your-auth-token
```

**Response:** `200 OK`
```json
{
  "message": "Payment verified successfully",
  "payment": {...}
}
```

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 429 | Too Many Requests |
| 500 | Internal Server Error |

## Pagination

All list endpoints support pagination:

```json
{
  "count": 100,
  "next": "http://api.example.com/endpoint/?page=2",
  "previous": null,
  "results": [...]
}
```

## Filtering

Use query parameters to filter results:

```
GET /rooms/rooms/?status=available&floor=1
GET /bookings/bookings/?status=confirmed&is_paid=true
```

## Ordering

Use the `ordering` parameter:

```
GET /rooms/rooms/?ordering=room_number
GET /rooms/rooms/?ordering=-created_at  # Descending
```

## Search

Use the `search` parameter:

```
GET /rooms/rooms/?search=deluxe
GET /rooms/categories/?search=suite
```

## Examples

### Complete Booking Flow

1. **Search for available rooms**
```bash
curl -X GET "http://localhost:8000/api/v1/rooms/rooms/?status=available"
```

2. **Check room availability**
```bash
curl -X GET "http://localhost:8000/api/v1/rooms/rooms/1/availability/?check_in=2024-01-01&check_out=2024-01-05"
```

3. **Create booking**
```bash
curl -X POST "http://localhost:8000/api/v1/bookings/bookings/" \
  -H "Authorization: Token your-token" \
  -H "Content-Type: application/json" \
  -d '{
    "room_id": 1,
    "check_in_date": "2024-01-01",
    "check_out_date": "2024-01-05",
    "num_guests": 2
  }'
```

4. **Initiate payment** (via web interface)
Visit: `http://localhost:8000/payments/initiate/{booking_number}/`

5. **Verify payment**
```bash
curl -X POST "http://localhost:8000/api/v1/payments/payments/1/verify/" \
  -H "Authorization: Token your-token"
```

## Webhooks

### Paystack Webhook

Configure webhook URL in Paystack dashboard:
```
https://your-app.onrender.com/payments/webhook/
```

The system will automatically process payment confirmations.

## Support

For API support:
- Email: api-support@hotel.com
- Documentation: https://your-app.onrender.com/api/docs/
