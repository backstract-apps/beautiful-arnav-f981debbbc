from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Cats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    birth_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadCats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    birth_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Photos(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPhotos(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Milestones(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    event_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMilestones(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    event_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Traits(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    value: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTraits(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMilestones(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    event_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMilestonesId(BaseModel):
    id: Union[int, float] = Field(...)
    cat_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    event_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    birth_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCatsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    birth_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTraits(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTraitsId(BaseModel):
    id: Union[int, float] = Field(...)
    cat_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPhotos(BaseModel):
    cat_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPhotosId(BaseModel):
    id: Union[int, float] = Field(...)
    cat_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    is_hero: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for get_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCatsIdQueryParams(BaseModel):
    """Query parameter validation for get_cats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTraitsIdQueryParams(BaseModel):
    """Query parameter validation for get_traits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTraitsIdQueryParams(BaseModel):
    """Query parameter validation for delete_traits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
