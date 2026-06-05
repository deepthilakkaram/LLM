from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:Deepthi123@localhost:5432/llm_gateway"

engine = create_engine(DATABASE_URL)

conn = engine.connect()

print("Database Connected Successfully!")