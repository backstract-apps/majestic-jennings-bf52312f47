from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Organizations(BaseModel):
    name: Optional[str]=None
    plan_tier: Optional[str]=None
    page_config: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrganizations(BaseModel):
    name: Optional[str]=None
    plan_tier: Optional[str]=None
    page_config: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    name: Optional[str]=None
    status: Optional[str]=None
    captured_at_dt: Optional[Any]=None


class ReadLeads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    name: Optional[str]=None
    status: Optional[str]=None
    captured_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MetricSnapshots(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    snapshot_date_dt: Optional[Any]=None
    mrr: Optional[float]=None
    active_users: Optional[Union[int, float]]=None
    new_signups: Optional[Union[int, float]]=None


class ReadMetricSnapshots(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    snapshot_date_dt: Optional[Any]=None
    mrr: Optional[float]=None
    active_users: Optional[Union[int, float]]=None
    new_signups: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostOrganizations(BaseModel):
    name: Optional[str]=None
    plan_tier: Optional[str]=None
    page_config: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrganizationsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    plan_tier: Optional[str]=None
    page_config: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    name: Optional[str]=None
    status: Optional[str]=None
    captured_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    name: Optional[str]=None
    status: Optional[str]=None
    captured_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMetricSnapshots(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    snapshot_date_dt: Optional[str]=None
    mrr: Optional[Any]=None
    active_users: Optional[Union[int, float]]=None
    new_signups: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutMetricSnapshotsId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    snapshot_date_dt: Optional[str]=None
    mrr: Optional[Any]=None
    active_users: Optional[Union[int, float]]=None
    new_signups: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for get_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMetricSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_metric_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMetricSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_metric_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
