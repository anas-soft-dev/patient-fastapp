from pydantic import BaseModel, Field, EmailStr, constr,ConfigDict, field_validator
from enum import Enum
from typing import List
from datetime import date

class Gender(str, Enum):
    male = "Male"
    female = "Female"

class BloodGroup(str, Enum):
    a_pos = "A+"
    a_neg = "A-"
    b_pos = "B+"
    b_neg = "B-"
    ab_pos = "AB+"
    ab_neg = "AB-"
    o_pos = "O+"
    o_neg = "O-"

class Address(BaseModel):
    street: str = Field(min_length=3,examples=["stree 2, Abdullahpur"])
    city: str = Field(min_length=3,examples=["Faislabad"])
    province: str = Field(min_length=3,examples=["Punjab"])

class Insurance(BaseModel):
    company : str = Field(min_length=3,examples=["Health Care"])
    policy_number: str = Field(min_length=3,examples=["HC123"])


class Patient(BaseModel):
    name: str = Field(min_length=3,max_length=50,examples=["Qamar"])
    email: EmailStr
    phone: str = Field(min_length=10, max_length=15, examples=["03456789122"])
    age: int = Field(gt=0,ls=120)
    gender: Gender
    disease: List[constr(min_length=1)] = Field(min_length=1)
    is_admitted: bool
    date: str
    address: Address
    insurance: Insurance
    blood_group: BloodGroup

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        part = value[:2]
        print(part)
        if part != "03":
            raise ValueError("phone muts start with 03")
        return value
    
    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        parts = value.split("@")
        if parts[1] != "gmail.com":
            raise ValueError("email should only be gmail.com")
        return value
    model_config = ConfigDict(extra="ignore")

