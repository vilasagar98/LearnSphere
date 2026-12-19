from fastapi import FastAPI, HTTPException
from sqlalchemy import select

from app.database.db import engine, SessionLocal
from app.models.learning_path import Base, LearningPath

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/health")
def health():
    return {
        "service": "learning-path",
        "status": "UP",
        "version": "1.0"
    }


@app.post("/paths")
def create_path(path: dict):

    db = SessionLocal()

    learning_path = LearningPath(
        title=path["title"],
        level=path["level"],
        duration=path["duration"]
    )

    db.add(learning_path)
    db.commit()
    db.refresh(learning_path)

    return {
        "id": learning_path.id,
        "title": learning_path.title,
        "level": learning_path.level,
        "duration": learning_path.duration
    }


@app.get("/paths")
def get_paths():

    db = SessionLocal()

    paths = db.execute(
        select(LearningPath)
    ).scalars().all()

    return [
        {
            "id": p.id,
            "title": p.title,
            "level": p.level,
            "duration": p.duration
        }
        for p in paths
    ]


@app.get("/paths/{path_id}")
def get_path(path_id: int):

    db = SessionLocal()

    path = db.get(LearningPath, path_id)

    if not path:
        raise HTTPException(
            status_code=404,
            detail="Learning Path Not Found"
        )

    return {
        "id": path.id,
        "title": path.title,
        "level": path.level,
        "duration": path.duration
    }


@app.delete("/paths/{path_id}")
def delete_path(path_id: int):

    db = SessionLocal()

    path = db.get(LearningPath, path_id)

    if not path:
        raise HTTPException(
            status_code=404,
            detail="Learning Path Not Found"
        )

    db.delete(path)
    db.commit()

    return {
        "message": "Learning Path Deleted"
    }
