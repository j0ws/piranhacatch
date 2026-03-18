import os
import re
from typing import Optional, List
from fastapi import FastAPI, Request, HTTPException, Depends, Header
from pydantic import BaseModel
from supabase import create_client, Client
from starlette.middleware.base import BaseHTTPMiddleware

# --- Pydantic Models for JSONB Validation ---

class Link(BaseModel):
    title: str
    url: str

class ContentData(BaseModel):
    title: str
    description: Optional[str] = None
    links: List[Link] = []

class BrandingData(BaseModel):
    primary_color: str
    secondary_color: str
    logo_url: Optional[str] = None

class ProfessionalProfile(BaseModel):
    tenant_id: str
    slug: str
    branding: BrandingData
    content: ContentData

# --- Supabase Setup ---
SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")

# Initialize client if env vars are present (to allow mock testing)
supabase: Optional[Client] = None
if SUPABASE_URL and SUPABASE_KEY:
    try:
        supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    except Exception as e:
        print(f"Error initializing Supabase: {e}")

app = FastAPI(title="Multitenant SaaS Backend")

# --- Middleware ---
# (Using run_in_threadpool if necessary for real async, but keeping simple for Vercel/lambda)
from fastapi.concurrency import run_in_threadpool

class TenantMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Identifies the professional by the URL slug
        match = re.search(r"^/public/([^/]+)", request.url.path)
        slug = match.group(1) if match else None

        if slug:
            request.state.slug = slug
            if supabase:
                try:
                    # Offload the synchronous supabase call to a threadpool to prevent blocking the event loop
                    def fetch_tenant():
                        return supabase.table("professionals").select("tenant_id, branding, content").eq("slug", slug).execute()

                    res = await run_in_threadpool(fetch_tenant)
                    if res.data:
                        request.state.tenant_id = res.data[0].get("tenant_id")
                        request.state.public_data = res.data[0] # cache it for the route
                except Exception:
                    pass

        response = await call_next(request)
        return response

app.add_middleware(TenantMiddleware)

# --- Auth Dependency ---
def get_current_user(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = authorization.split(" ")[1]

    if supabase:
        try:
            user_res = supabase.auth.get_user(token)
            if not user_res or not user_res.user:
                raise HTTPException(status_code=401, detail="Invalid token")
            return user_res.user
        except Exception as e:
            raise HTTPException(status_code=401, detail=str(e))

    # Mock user for testing when Supabase is not configured
    class MockUser:
        id = "mock-tenant-id"
    return MockUser()

# --- Routes ---

@app.get("/public/{slug}")
async def get_public_profile(slug: str, request: Request):
    """
    Returns 'branding' and 'content' to render a Carrd-like Landing Page.
    """
    if supabase:
        # Avoid redundant DB calls by using data cached from the middleware
        if hasattr(request.state, "public_data"):
             return {
                 "branding": request.state.public_data.get("branding"),
                 "content": request.state.public_data.get("content")
             }

        # Fallback if middleware didn't set it for some reason
        res = supabase.table("professionals").select("branding, content").eq("slug", slug).execute()
        if not res.data:
            raise HTTPException(status_code=404, detail="Professional not found")
        return res.data[0]

    # Mock response for testing
    return {
        "branding": {"primary_color": "#000000", "secondary_color": "#ffffff", "logo_url": None},
        "content": {"title": f"Profile for {slug}", "description": "Mock description", "links": []}
    }

@app.get("/admin/dashboard")
async def get_admin_dashboard(user = Depends(get_current_user)):
    """
    Protected route for the professional to manage appointments and edit profile.
    """
    tenant_id = user.id
    profile_data = None
    appointments = []

    if supabase:
        profile_res = supabase.table("professionals").select("*").eq("tenant_id", tenant_id).execute()
        if profile_res.data:
            profile_data = profile_res.data[0]

        appointments_res = supabase.table("appointments").select("*").eq("tenant_id", tenant_id).execute()
        if appointments_res.data:
            appointments = appointments_res.data

    return {
        "profile": profile_data,
        "appointments": appointments
    }

@app.post("/admin/dashboard")
async def update_admin_profile(profile: ProfessionalProfile, user = Depends(get_current_user)):
    """
    Updates the professional profile.
    """
    if profile.tenant_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this tenant")

    if supabase:
        res = supabase.table("professionals").upsert(profile.model_dump()).execute()
        return {"message": "Profile updated", "data": res.data}

    return {"message": "Profile updated (mock)", "data": profile.model_dump()}
