"""
FastAPI middleware
"""
from fastapi import Request


async def process_middleware(request: Request, call_next):
    pass
