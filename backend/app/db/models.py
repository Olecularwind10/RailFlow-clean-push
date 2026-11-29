from datetime import datetime, timezone
from enum import Enum as PyEnum
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4

from sqlalchemy import (
    ARRAY,
    Boolean,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID as PG_UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class DepartmentEnum(str, PyEnum):
    PWAY = "PWAY"
    TRD = "TRD"
    SNDT = "SNDT"


class TaskStatusEnum(str, PyEnum):
    PENDING = "PENDING"
    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class PriorityTierEnum(str, PyEnum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class SectionModel(Base):
    __tablename__ = "sections"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    division: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    length_km: Mapped[float] = mapped_column(Float, nullable=False)
    traffic_density_gmt: Mapped[float] = mapped_column(Float, nullable=False)
    is_electrified: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    tasks: Mapped[List["MaintenanceTaskModel"]] = relationship(
        "MaintenanceTaskModel", back_populates="section", cascade="all, delete-orphan"
    )


class MaintenanceTaskModel(Base):
    __tablename__ = "maintenance_tasks"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    department: Mapped[DepartmentEnum] = mapped_column(
        Enum(DepartmentEnum, native_enum=False), nullable=False, index=True
    )
    section_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("sections.id", ondelete="CASCADE"), nullable=False, index=True
    )
    start_km: Mapped[float] = mapped_column(Float, nullable=False)
    end_km: Mapped[float] = mapped_column(Float, nullable=False)
    required_duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[TaskStatusEnum] = mapped_column(
        Enum(TaskStatusEnum, native_enum=False), default=TaskStatusEnum.PENDING, nullable=False, index=True
    )

    priority_tier: Mapped[Optional[PriorityTierEnum]] = mapped_column(
        Enum(PriorityTierEnum, native_enum=False), nullable=True, index=True
    )
    composite_priority_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    failure_risk_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    priority_breakdown: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, nullable=True)
    risk_factors: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, nullable=True)

    required_crew_types: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False, default=list)
    required_equipment: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False, default=list)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    section: Mapped["SectionModel"] = relationship("SectionModel", back_populates="tasks")

    __table_args__ = (
        Index("idx_task_dept_status", "department", "status"),
    )