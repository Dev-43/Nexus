from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import roadmap

app = FastAPI(
    title="Nexus API",
    description="Backend API for the Nexus AI-Driven Dynamic Skill Roadmap application."
)

# Configure CORS for Next.js frontend running on localhost:3000
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the roadmap router
app.include_router(roadmap.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Nexus API backend!"}
