import pytest
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool  import StaticPool
from fastapi.testclient import TestClient
from main import app
from core.database import get_session
from models.Admin import Admin

@pytest.fixture(name= "session")
def session_fixture():
    engine = create_engine("sqlite://",connect_args={"ckeck_same_thread": False}, poolclass= StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield  session

@pytest.fixture(name= "client")
def client_fixure(session: Session):
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()

@pytest.fixture
def admin_user(session: Session):
    admin = Admin(email="admin@test.com",mtp= "1234")
    session.add(admin)
    session.commit()
    return admin
    