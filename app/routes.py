from fastapi import APIRouter
from services.scraper import get_price
from services.db_services import fetch_top_items, connect_db ,search_items

router = APIRouter()

@router.get("/")
def read_root():
    return {"message": "Hello from Python backend!"}


@router.get("/head")
def track_price():
    return fetch_top_items(connect_db())

@router.get("/search")
def search_items(keyword: str):
    conn = connect_db()
    return search_items(conn, keyword)