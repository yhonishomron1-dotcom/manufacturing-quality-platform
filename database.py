from pathlib import Path
from datetime import datetime
from sqlalchemy import create_engine, String, Float, DateTime, Integer, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

class Base(DeclarativeBase):
    pass

class Measurement(Base):
    __tablename__ = "measurements"
    id: Mapped[int] = mapped_column(primary_key=True)
    batch_id: Mapped[str] = mapped_column(String(80), index=True)
    characteristic: Mapped[str] = mapped_column(String(120))
    subgroup: Mapped[int] = mapped_column(Integer)
    reading: Mapped[float] = mapped_column(Float)
    unit: Mapped[str] = mapped_column(String(30), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Batch(Base):
    __tablename__ = "batches"
    id: Mapped[int] = mapped_column(primary_key=True)
    batch_id: Mapped[str] = mapped_column(String(80), unique=True)
    product_code: Mapped[str] = mapped_column(String(80))
    status: Mapped[str] = mapped_column(String(40), default="Under review")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

def make_session(db_path="data/quality.db"):
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{path.as_posix()}", future=True)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, expire_on_commit=False)()

def seed_demo(session):
    if session.scalar(select(Batch.id).limit(1)) is not None:
        return
    session.add(Batch(batch_id="DEMO-BATCH-001", product_code="DEMO-PRODUCT-01"))
    # Synthetic measurements: 20 subgroups × 5 readings, around 10.0 units.
    import numpy as np
    rng = np.random.default_rng(2026)
    rows = []
    for subgroup in range(1, 21):
        for reading in rng.normal(10.0, 0.18, 5):
            rows.append(Measurement(batch_id="DEMO-BATCH-001", characteristic="Demo dimension",
                                    subgroup=subgroup, reading=float(reading), unit="mm"))
    session.add_all(rows)
    session.commit()
