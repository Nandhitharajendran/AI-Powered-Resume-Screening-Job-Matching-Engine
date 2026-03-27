import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_register():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        response = await ac.post(
            "/register",
            json={
                "email": "test@test.com",
                "password": "123456"
            }
        )

    assert response.status_code == 200


@pytest.mark.asyncio
async def test_login():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        response = await ac.post(
            "/login",
            json={
                "email": "test@test.com",
                "password": "123456"
            }
        )

    assert response.status_code == 200


@pytest.mark.asyncio
async def test_create_job():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        response = await ac.post(
            "/jobs",
            json={
                "title": "Backend Developer",
                "description": "Python FastAPI developer",
                "required_skills": ["Python","FastAPI"]
            }
        )

    assert response.status_code == 200


@pytest.mark.asyncio
async def test_matching():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        response = await ac.post(
            "/match",
            params={
                "resume_text": "I know Python and FastAPI",
                "job_text": "Python FastAPI developer required"
            }
        )

    assert response.status_code == 200