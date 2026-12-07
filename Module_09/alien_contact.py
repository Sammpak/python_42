from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from typing import Optional
from typing import Self

class Contact_type(str, Enum):
    RADIO="Radio"
    VISUAL="Visual"
    PHYSICAL="Physical"
    TELEPATHIC="Telephatic"


class alient_contact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    time: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: Contact_type
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1400)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def check_contact_id(self) -> Self:
        if self.contact_id[0] != 'A' and self.contact_id[1] != 'C':
            raise ValueError("contact_id doesn't start with 'A' and 'C'")
        return self

    @model_validator(mode="after")
    def check_physical_verif(self) -> Self:
        if self.contact_type == Contact_type.PHYSICAL and self.is_verified is False:
            raise ValueError("Mission physical is not verified")
        return self

    @model_validator(mode="after")
    def check_telepthic_count(self) -> Self:
        if self.contact_type == Contact_type.TELEPATHIC and self.witness_count < 3:
            raise ValueError("Mission telepathic doesn't have enough witness")        
        return self

    @model_validator(mode="after")
    def check_signal_message(self) -> Self:
        if self.signal_strength > 7 and self.message_received is None:
            raise ValueError("Strong signal must have signal")        
        return self


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    print("======================================")

    try:
        contact = alient_contact(
            contact_id="AC_2024_001",
            location="Area 51, Nevada",
            time=datetime.now(),
            contact_type=Contact_type.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"])
    print()
    print("======================================")
    print("Expected validation error:")
    try:
        contact_2 = alient_contact(
            contact_id="AC_2024_002",
            location="Chez moi",
            time=datetime.now(),
            contact_type=Contact_type.TELEPATHIC,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"])
    