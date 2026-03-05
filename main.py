from fastapi import FastAPI
from api.routers import auth, resources, bookings

app = FastAPI(title="Smart Booking Platform")

app.include_router(auth.router)
app.include_router(resources.router)
app.include_router(bookings.router)