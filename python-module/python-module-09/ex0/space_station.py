from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional

class SpaceStation(BaseModel) :
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100)
    oxygen_level: float = Field(ge=0.0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)
    
def main() -> None :
    print("Space Station Data Validation")
    print("========================================")
    space = SpaceStation(
        station_id="ISS001",
        name="International Space Station", 
        crew_size=6, 
        power_level=85.5, 
        oxygen_level=92.3, 
        last_maintenance=datetime(day=24, month=4, year=2009), 
        is_operational=True, 
        notes=""
    )
    print("Valid station created:")
    print(f"ID: {space.station_id}")
    print(f"Name: {space.name}")
    print(f"Crew: {space.crew_size} people")
    print(f"Power: {space.power_level}%")
    print(f"Oxygen: {space.oxygen_level}%")
    print(f"Status: {'Operational' if space.is_operational else 'Non-Operational'}")
    print()
    print("========================================")
    print("Expected validation error:")
    try:
        invalid_space = SpaceStation(
            station_id="ISS001", 
            name="International Space Station", 
            crew_size=25, 
            power_level=85.5, 
            oxygen_level=92.3, 
            last_maintenance=datetime(day=24, month=4, year=2009), 
            is_operational=True, 
            notes=""
        )
        print("Valid station created:")
        print(f"ID: {invalid_space.station_id}")
        print(f"Name: {invalid_space.name}")
        print(f"Crew: {invalid_space.crew_size} people")
        print(f"Power: {invalid_space.power_level}%")
        print(f"Oxygen: {invalid_space.oxygen_level}%")
        print(f"Status: {'Operational' if invalid_space.is_operational else 'Non-Operational'}")
    except ValidationError as e:
        print(e.errors()[0]['msg'])
   
             
if __name__ == "__main__" :
    main()