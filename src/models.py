from pydantic import BaseModel, Field, field_validator

class VMConfig(BaseModel):
    name: str = Field(..., min_length=2, max_length=20)
    ram: int = Field(..., gt=0, le=128) # RAM between 1 and 128GB
    cpu: int = Field(..., gt=0, le=32)  # CPU between 1 and 32 cores
    os: str = Field(default="Ubuntu 22.04")

    @field_validator('name')
    @classmethod
    def name_must_be_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('VM name must be alphanumeric (no spaces or special chars)')
        return v
    
    