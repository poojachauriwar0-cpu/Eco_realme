import os

from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import uvicorn

# Import database and routes
from app.database import create_tables, get_db, seed_directory_data
from app.routes import auth_routes, appointment_routes, directory_routes

# Create FastAPI app
app = FastAPI(
    title="BookEasy - Appointment Booking System",
    description="A modern appointment booking system built with FastAPI and Python",
    version="1.0.0"
)

default_origins = "http://localhost:8080,http://127.0.0.1:8080,http://localhost:5173,http://127.0.0.1:5173"
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", default_origins).split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup templates
templates = Jinja2Templates(directory="templates")

# Mount static files (if you have any)
# app.mount("/static", StaticFiles(directory="static"), name="static")

# Include API routes
app.include_router(auth_routes.router)
app.include_router(appointment_routes.router)
app.include_router(directory_routes.router)

# Create database tables on startup
@app.on_event("startup")
async def startup_event():
    create_tables()
    seed_directory_data()

# Homepage route
@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    """Serve the homepage."""
    return templates.TemplateResponse("index.html", {"request": request})

# Login page route
@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Serve the login page."""
    return templates.TemplateResponse("login.html", {"request": request})

# Signup page route
@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    """Serve the signup page."""
    return templates.TemplateResponse("signup.html", {"request": request})

# Appointments admin page route
@app.get("/appointments", response_class=HTMLResponse)
async def appointments_page(request: Request):
    """Serve the appointments admin page."""
    return templates.TemplateResponse("appointments.html", {"request": request})

# Contact page route (placeholder)
@app.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request):
    """Serve a simple contact page."""
    contact_html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Contact - BookEasy</title>
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
        <link href="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css" rel="stylesheet">
        <script src="https://unpkg.com/lucide@latest/dist/umd/lucide.js"></script>
        <style>body { font-family: 'Poppins', sans-serif; }</style>
    </head>
    <body class="bg-gray-50 min-h-screen">
        <nav class="bg-white border-b border-gray-200">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="flex justify-between h-16">
                    <div class="flex items-center">
                        <a href="/" class="flex items-center">
                            <i data-lucide="calendar" class="h-8 w-8 text-purple-600"></i>
                            <span class="ml-2 text-xl font-bold text-gray-900">BookEasy</span>
                        </a>
                    </div>
                    <div class="flex items-center space-x-4">
                        <a href="/" class="text-gray-700 hover:text-purple-600 px-3 py-2 rounded-md">
                            <i data-lucide="home" class="w-4 h-4 inline mr-2"></i>Home
                        </a>
                    </div>
                </div>
            </div>
        </nav>

        <div class="max-w-4xl mx-auto px-4 py-16 sm:px-6 lg:px-8">
            <div class="text-center">
                <h1 class="text-4xl font-bold text-gray-900 mb-4">Contact Us</h1>
                <p class="text-lg text-gray-600 mb-8">Get in touch with us for any questions or support</p>
                
                <div class="grid md:grid-cols-3 gap-8">
                    <div class="bg-white p-6 rounded-lg shadow">
                        <i data-lucide="phone" class="w-8 h-8 text-purple-600 mx-auto mb-4"></i>
                        <h3 class="font-semibold mb-2">Phone</h3>
                        <p class="text-gray-600">+1 (555) 123-4567</p>
                    </div>
                    <div class="bg-white p-6 rounded-lg shadow">
                        <i data-lucide="mail" class="w-8 h-8 text-purple-600 mx-auto mb-4"></i>
                        <h3 class="font-semibold mb-2">Email</h3>
                        <p class="text-gray-600">info@bookeasy.com</p>
                    </div>
                    <div class="bg-white p-6 rounded-lg shadow">
                        <i data-lucide="map-pin" class="w-8 h-8 text-purple-600 mx-auto mb-4"></i>
                        <h3 class="font-semibold mb-2">Office</h3>
                        <p class="text-gray-600">123 Business Street<br>Suite 100, City, State 12345</p>
                    </div>
                </div>
                
                <div class="mt-12">
                    <a href="/" class="bg-purple-600 hover:bg-purple-700 text-white px-6 py-3 rounded-lg">
                        <i data-lucide="arrow-left" class="w-4 h-4 inline mr-2"></i>
                        Back to Homepage
                    </a>
                </div>
            </div>
        </div>

        <script>lucide.createIcons();</script>
    </body>
    </html>
    """
    return HTMLResponse(content=contact_html, status_code=200)

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "BookEasy API is running"}

# API documentation redirect
@app.get("/api")
async def api_docs():
    """Redirect to API documentation."""
    return {"message": "Visit /docs for API documentation"}

if __name__ == "__main__":
    # Run the application
    uvicorn.run(
        "main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True,
        log_level="info"
    )
