from pydantic import model_validator, BaseModel, Field, ValidationError
from enum import Enum
from datetime import datetime


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):

    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validation(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with \"M\"")
        if not any(cm.rank in (Rank.commander, Rank.captain)
                   for cm in self.crew):
            raise ValueError(
                "Mission must have at least one Commander or Captain")
        experienced = sum(1 for cm in self.crew if cm.years_experience >= 5)
        if self.duration_days > 365 and experienced < len(self.crew) / 2:
            raise ValueError(
                "Long missions (> 365 days) need 50% experienced crew "
                "(5+ years)")
        if not all(cm.is_active for cm in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main():
    print("Space Mission Crew Validation")
    print("=========================================")
    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime(year=2024, month=7, day=1),
        duration_days=900,
        budget_millions=2500.0,
        crew=[
            CrewMember(member_id="CM001", name="Sarah Connor",
                       rank=Rank.commander, age=45,
                       specialization="Mission Command",
                       years_experience=20),
            CrewMember(member_id="CM002", name="John Smith",
                       rank=Rank.lieutenant, age=35,
                       specialization="Navigation", years_experience=8),
            CrewMember(member_id="CM003", name="Alice Johnson",
                       rank=Rank.officer, age=28,
                       specialization="Engineering", years_experience=3),
        ],
    )
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for cm in mission.crew:
        print(f"- {cm.name} ({cm.rank.value}) - {cm.specialization}")
    print()
    print("=========================================")
    print("Expected validation error:")
    try:
        SpaceMission(
            mission_id="M2025_MOON",
            mission_name="Moon Base Survey",
            destination="Moon",
            launch_date=datetime(year=2025, month=3, day=15),
            duration_days=120,
            budget_millions=800.0,
            crew=[
                CrewMember(member_id="CM004", name="Bob Lee",
                           rank=Rank.officer, age=30,
                           specialization="Science", years_experience=6),
                CrewMember(member_id="CM005", name="Eva Green",
                           rank=Rank.cadet, age=22,
                           specialization="Medical", years_experience=1),
            ],
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
