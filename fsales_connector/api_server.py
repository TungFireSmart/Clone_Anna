import os
from typing import Optional
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

from connector.service import FSalesService
from connector.cache import full_sync, cache_stats
from connector.db import fetch_one

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

API_KEY = os.getenv('FSALES_CONNECTOR_API_KEY', '')
svc = FSalesService()
app = FastAPI(title='FSales Connector API', version='1.0.0')


def check_key(x_api_key: Optional[str]):
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail='Invalid API key')


class LeadCreate(BaseModel):
    name: str
    phone: str
    need: str
    owner: str
    creator: str
    company: str = ''
    mst: str = ''
    address: str = ''
    title: str = 'chưa đặt tên vụ việc'


class LeadUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    mst: Optional[str] = None
    need: Optional[str] = None
    status: Optional[str] = None
    owner: Optional[str] = None
    address: Optional[str] = None


class QuoteCreate(BaseModel):
    lead_id: int
    user: str
    title: str = 'Cần đổi tên của báo giá này!'


class QuoteUpdate(BaseModel):
    lead_id: Optional[int] = None
    ngaythang: Optional[str] = None
    noi_dung: Optional[str] = None
    user: Optional[str] = None
    dien_thoai: Optional[str] = None
    sum8: Optional[int] = None
    sum10: Optional[int] = None
    sotien: Optional[int] = None
    sum0: Optional[int] = None
    gia_nhap_tay: Optional[str] = None
    tieu_de: Optional[str] = None
    ghi_chu: Optional[str] = None
    dat_hang: Optional[str] = None
    thanh_toan: Optional[str] = None


class OrderCreate(BaseModel):
    so_bg: int
    creator: str


class CompanyUpsert(BaseModel):
    mst: str
    name: str
    address: str = ''
    phone: str = ''
    email: str = ''
    representative: str = ''
    contact_name: str = ''
    contact_phone: str = ''


class ContactUpsert(BaseModel):
    phone: str
    name: str
    email: str = ''
    company: str = ''
    mst: str = ''
    address: str = ''


@app.get('/health')
def health(x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    row = fetch_one('SELECT 1 AS ok')
    return {'ok': bool(row and row.get('ok') == 1)}


@app.post('/leads')
def create_lead(body: LeadCreate, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.create_lead(body.name, body.phone, body.need, body.owner, body.creator, body.company, body.mst, body.address, body.title)


@app.patch('/leads/{lead_id}')
def update_lead(lead_id: int, body: LeadUpdate, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    fields = {
        'name': body.name,
        'sdt': body.phone,
        'email': body.email,
        'company': body.company,
        'mst': body.mst,
        'yc': body.need,
        'status': body.status,
        'phu_trach': body.owner,
        'address': body.address,
    }
    fields = {k: v for k, v in fields.items() if v is not None}
    return svc.update_lead(lead_id, **fields)


@app.delete('/leads/{lead_id}')
def soft_delete_lead(lead_id: int, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.soft_delete_lead(lead_id)


@app.get('/leads/search')
def search_leads(key: str, limit: int = 50, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.find_leads(key, limit)


@app.post('/quotes')
def create_quote(body: QuoteCreate, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.create_quote(body.lead_id, body.user, body.title)


@app.patch('/quotes/{so_bg}')
def update_quote(so_bg: int, body: QuoteUpdate, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    fields = {k: v for k, v in body.model_dump().items() if v is not None}
    return svc.update_quote(so_bg, **fields)


@app.post('/orders/from-quote')
def create_order(body: OrderCreate, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.create_order_from_quote(body.so_bg, body.creator)


@app.post('/crm/company')
def upsert_company(body: CompanyUpsert, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.upsert_company(body.mst, body.name, body.address, body.phone, body.email, body.representative, body.contact_name, body.contact_phone)


@app.post('/crm/contact')
def upsert_contact(body: ContactUpsert, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.upsert_contact(body.phone, body.name, body.email, body.company, body.mst, body.address)


@app.post('/cache/sync')
def sync_cache(x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    full_sync()
    return {'synced': True}


@app.get('/cache/stats')
def get_cache_stats(x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return cache_stats()


@app.get('/integrity/check')
def integrity_check(limit: int = 50, x_api_key: Optional[str] = Header(default=None)):
    check_key(x_api_key)
    return svc.integrity_check(limit)
