from fastapi import FastAPI, Request, Depends, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import init_db, get_db
from models import Project, ContactMessage, ProfileInfo

app = FastAPI(title="Personal Site")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
async def startup():
    await init_db()
    # Seed default data if empty
    from database import async_session
    async with async_session() as session:
        result = await session.execute(select(ProfileInfo).limit(1))
        if result.scalar_one_or_none() is None:
            profile = ProfileInfo(
                full_name="Иван Петров",
                title="Full-Stack Developer",
                bio="Привет! Я разработчик с 5+ летним опытом создания веб-приложений. "
                    "Специализируюсь на Python, FastAPI, React и PostgreSQL. "
                    "Люблю создавать чистый, эффективный код и решать сложные задачи.",
                avatar_url="",
                github_url="https://github.com",
                linkedin_url="https://linkedin.com",
                telegram_url="https://t.me",
                email="ivan@example.com",
                location="Москва, Россия"
            )
            session.add(profile)

            # Add sample projects
            projects = [
                Project(
                    title="E-commerce Platform",
                    description="Полнофункциональная платформа электронной коммерции с корзиной, оплатой и панелью администратора.",
                    tech_stack="Python, FastAPI, React, PostgreSQL, Redis",
                    github_url="https://github.com",
                    demo_url="https://example.com",
                    is_published=True
                ),
                Project(
                    title="Task Manager API",
                    description="RESTful API для управления задачами с аутентификацией, ролями и real-time уведомлениями через WebSocket.",
                    tech_stack="Python, FastAPI, SQLAlchemy, JWT, WebSocket",
                    github_url="https://github.com",
                    is_published=True
                ),
                Project(
                    title="Analytics Dashboard",
                    description="Интерактивный дашборд для визуализации данных с графиками, фильтрами и экспортом отчётов.",
                    tech_stack="Python, FastAPI, D3.js, PostgreSQL, Docker",
                    github_url="https://github.com",
                    demo_url="https://example.com",
                    is_published=True
                ),
                Project(
                    title="Chat Application",
                    description="Real-time чат-приложение с поддержкой групповых чатов, отправки файлов и шифрования сообщений.",
                    tech_stack="Python, FastAPI, WebSocket, React, Redis",
                    github_url="https://github.com",
                    is_published=True
                ),
            ]
            for p in projects:
                session.add(p)

            await session.commit()


@app.get("/")
async def index(request: Request, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ProfileInfo).limit(1))
    profile = result.scalar_one_or_none()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "profile": profile,
        "page": "home"
    })


@app.get("/projects")
async def projects(request: Request, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Project).where(Project.is_published == True).order_by(Project.created_at.desc())
    )
    projects_list = result.scalars().all()
    return templates.TemplateResponse("projects.html", {
        "request": request,
        "projects": projects_list,
        "page": "projects"
    })


@app.get("/contact")
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {
        "request": request,
        "page": "contact",
        "success": False
    })


@app.post("/contact")
async def contact_submit(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(""),
    message: str = Form(...),
    db: AsyncSession = Depends(get_db)
):
    contact_msg = ContactMessage(
        name=name,
        email=email,
        subject=subject,
        message=message
    )
    db.add(contact_msg)
    await db.commit()

    return templates.TemplateResponse("contact.html", {
        "request": request,
        "page": "contact",
        "success": True
    })


@app.get("/api/projects")
async def api_projects(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Project).where(Project.is_published == True).order_by(Project.created_at.desc())
    )
    projects_list = result.scalars().all()
    return {
        "projects": [
            {
                "id": p.id,
                "title": p.title,
                "description": p.description,
                "tech_stack": p.tech_stack,
                "github_url": p.github_url,
                "demo_url": p.demo_url,
            }
            for p in projects_list
        ]
    }
