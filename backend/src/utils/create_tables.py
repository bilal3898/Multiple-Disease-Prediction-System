from src.config.database import engine, Base
from src.models.prediction import PredictionRequest, PredictionResult

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")


if __name__ == "__main__":
    create_tables()
