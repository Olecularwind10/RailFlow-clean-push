from typing import Dict, Any, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import SectionModel, MaintenanceTaskModel


class RailFlowRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save_seed_data(self, seed_data: Dict[str, Any]) -> None:
        for sec_data in seed_data.get("sections", []):
            section = SectionModel(
                id=sec_data.get("id"),
                code=sec_data["code"],
                name=sec_data["name"],
                division=sec_data["division"],
                length_km=sec_data["length_km"],
                traffic_density_gmt=sec_data["traffic_density_gmt"],
                is_electrified=sec_data.get("is_electrified", True),
            )
            self.session.add(section)

        for task_data in seed_data.get("tasks", []):
            task = MaintenanceTaskModel(
                id=task_data.get("id"),
                title=task_data["title"],
                department=task_data["department"],
                section_id=task_data["section_id"],
                start_km=task_data["start_km"],
                end_km=task_data["end_km"],
                required_duration_minutes=task_data["required_duration_minutes"],
                status=task_data.get("status", "PENDING"),
                priority_tier=task_data.get("priority_tier"),
                composite_priority_score=task_data.get("composite_priority_score"),
                failure_risk_score=task_data.get("failure_risk_score"),
                priority_breakdown=task_data.get("priority_breakdown", {}),
                risk_factors=task_data.get("risk_factors", {}),
                required_crew_types=task_data.get("required_crew_types", []),
                required_equipment=task_data.get("required_equipment", []),
            )
            self.session.add(task)

        await self.session.commit()