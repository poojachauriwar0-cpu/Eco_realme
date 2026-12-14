# BookEasy - Python Appointment Booking System

A modern, full-featured appointment booking system built with **FastAPI** and **Python**.

## 🎯 Features

### 🔐 **Authentication System**
- User registration and login
- Secure password hashing
- JWT token-based authentication
- Session management

### 📅 **Appointment Booking**
- Online appointment scheduling
- Service selection (Consultation, Treatment, Follow-up)
- Date and time picker
- Real-time availability checking
- Maximum 30 appointments per day

### ⏱️ **Queue Management**
- Simple appointment numbering (1-30 per day)
- Waiting time calculation (30 minutes - 2 hours)
- Automatic queue updates
- Real-time status tracking

### 👥 **Admin Dashboard**
- View all pending appointments
- Mark appointments as completed
- Patient information management
- Summary statistics

### 💾 **Database Features**
- SQLite database (easily upgradeable to PostgreSQL)
- User profiles with complete information
- Appointment history tracking
- Login attempt logging

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Setup

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python run.py
   ```

4. **Access the application:**
   - **Homepage:** http://localhost:8000
   - **API Documentation:** http://localhost:8000/docs
   - **Admin Dashboard:** http://localhost:8000/appointments

## 📱 How to Use

### For Customers:
1. **Sign Up:** Create a new account at `/signup`
2. **Login:** Sign in at `/login`
3. **Book Appointment:** Click "Book Now" on homepage
4. **Get Confirmation:** Receive appointment number and waiting time

### For Admins:
1. **View Appointments:** Go to `/appointments`
2. **Manage Queue:** Mark appointments as completed
3. **Monitor Status:** View real-time statistics

## 🏗️ Technical Architecture

### Backend (FastAPI)
```
app/
├── database.py          # SQLAlchemy models and database config
├── auth.py             # Authentication utilities
├── schemas.py          # Pydantic request/response models
├── appointment_utils.py # Appointment logic and calculations
└── routes/
    ├── auth_routes.py      # Authentication endpoints
    └── appointment_routes.py # Appointment management endpoints
```

### Frontend (HTML + JavaScript)
```
templates/
├── index.html          # Homepage with booking form
├── login.html          # User login page
├── signup.html         # User registration page
└── appointments.html   # Admin dashboard
```

### Database Schema
- **Users:** Full profile with authentication data
- **Appointments:** Complete booking information with status
- **LoginAttempts:** Security audit trail

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/users` - List all users (admin)
- `GET /api/auth/login-attempts` - View login history (admin)

### Appointments
- `POST /api/appointments` - Book new appointment
- `GET /api/appointments` - List all appointments
- `GET /api/appointments/{number}` - Get appointment status
- `PUT /api/appointments/{number}/status` - Update appointment status
- `GET /api/appointments/available-slots/{date}` - Get available time slots

### Doctors and Hospitals
- `GET /api/doctors` - List doctors; accepts optional `q`, `specialization`, `hospital_id`, `min_experience`, and `min_rating` filters
- `GET /api/doctors/{id}` - Get a doctor profile, availability, reviews, and appointment statistics
- `GET /api/hospitals` - List hospitals with specialties and doctor counts
- `GET /api/hospitals/{id}` - Get hospital details and history

The React directory reads these endpoints from the FastAPI service at `http://127.0.0.1:8000` by default. Start the FastAPI service as well as the React development server. Set `VITE_API_BASE_URL` when the API is hosted at a different origin. The local SQLite database seeds sample directory profiles on startup; replace sample profile, review, rating, and appointment data with verified information before production.

## ⚙️ Configuration

### Environment Variables
Create a `.env` file for production:
```env
DATABASE_URL=sqlite:///./booking_app.db
SECRET_KEY=your-secret-key-here
```

### Database
- **Development:** SQLite (automatic setup)
- **Production:** PostgreSQL (change DATABASE_URL)

## 🔒 Security Features

- **Password Hashing:** bcrypt encryption
- **JWT Tokens:** Secure authentication
- **Input Validation:** Pydantic schemas
- **SQL Injection Protection:** SQLAlchemy ORM
- **CORS Configuration:** Configurable cross-origin requests

## 📊 Business Logic

### Appointment Numbering
- Simple numbering: 1, 2, 3... up to 30 per day
- Resets daily
- Sequential assignment

### Waiting Time Calculation
- **Minimum:** 30 minutes
- **Maximum:** 2 hours (120 minutes)
- **Formula:** 30 + (queue_position - 1) × 20 + random_variation
- **Auto-update:** Recalculates when appointments are completed

### Service Types
- **Consultation:** 30 minutes
- **Treatment:** 60 minutes  
- **Follow-up:** 20 minutes

## 🛠️ Development

### Running in Development Mode
```bash
python main.py
```

### Available Scripts
- `python run.py` - Start the application
- `python main.py` - Development server with auto-reload

### Adding New Features
1. **Database Models:** Add to `app/database.py`
2. **API Endpoints:** Create new route files in `app/routes/`
3. **Frontend Pages:** Add HTML templates in `templates/`
4. **Business Logic:** Add utilities in `app/`

## 🚀 Deployment

### Production Setup
1. **Set Environment Variables:**
   ```bash
   export DATABASE_URL="postgresql://user:pass@localhost/bookingdb"
   export SECRET_KEY="your-production-secret-key"
   ```

2. **Install Production Server:**
   ```bash
   pip install gunicorn
   ```

3. **Run with Gunicorn:**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
```

## 📈 Scaling Considerations

- **Database:** Upgrade to PostgreSQL for production
- **Authentication:** Consider Redis for session storage
- **File Storage:** Add cloud storage for uploads
- **Monitoring:** Add logging and metrics
- **Caching:** Implement Redis caching for performance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

- **Documentation:** Visit `/docs` when running the application
- **Issues:** Report bugs and feature requests
- **API Reference:** Interactive docs at `/docs` endpoint

---

**Built with ❤️ using FastAPI, SQLAlchemy, and modern Python web technologies.**
