from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import json
from pathlib import Path

# Step 1: FastAPI app create karo
app = FastAPI()

# Step 2: Allow frontend to connect (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # development ke liye sab allowed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Step 3: Database file setup
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database.json"

if not DB_PATH.exists():
    DB_PATH.write_text(json.dumps({"subscribers": [], "cart": []}, indent=2))

def read_db():
    return json.loads(DB_PATH.read_text())

def write_db(data):
    DB_PATH.write_text(json.dumps(data, indent=2))

# Step 4: Routes
@app.post("/subscribe")
def subscribe(email: str = Form(...)):
    db = read_db()
    if email in db["subscribers"]:
        return {"message": "Already subscribed!"}
    db["subscribers"].append(email)
    write_db(db)
    return {"message": "Subscribed successfully!"}

@app.post("/add-to-cart")
def add_to_cart(product: str = Form(...)):
    db = read_db()
    db["cart"].append(product)
    write_db(db)
    return {"message": f"{product} added to cart!"}

@app.get("/cart")
def get_cart():
    db = read_db()
    return {"cart": db["cart"]}

