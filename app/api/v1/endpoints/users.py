from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, User as UserSchema
from app.services.user import UserService

router = APIRouter()


@router.get("/", response_model=list[UserSchema])
async def read_users(
    db: AsyncSession = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    获取用户列表。
    """
    users = await UserService(db).get_multi(skip=skip, limit=limit)
    return users


@router.post("/", response_model=UserSchema)
async def create_user(
    *,
    db: AsyncSession = Depends(get_db),
    user_in: UserCreate,
) -> Any:
    """
    创建新用户。
    """
    user = await UserService(db).get_by_email(email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="该邮箱已被注册。",
        )
    user = await UserService(db).create(obj_in=user_in)
    return user


@router.get("/{user_id}", response_model=UserSchema)
async def read_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
) -> Any:
    """
    通过ID获取用户信息。
    """
    user = await UserService(db).get(id=user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="用户不存在。",
        )
    return user


@router.put("/{user_id}", response_model=UserSchema)
async def update_user(
    *,
    db: AsyncSession = Depends(get_db),
    user_id: int,
    user_in: UserUpdate,
) -> Any:
    """
    更新用户信息。
    """
    user = await UserService(db).get(id=user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="用户不存在。",
        )
    user = await UserService(db).update(db_obj=user, obj_in=user_in)
    return user


@router.delete("/{user_id}", response_model=UserSchema)
async def delete_user(
    *,
    db: AsyncSession = Depends(get_db),
    user_id: int,
) -> Any:
    """
    删除用户。
    """
    user = await UserService(db).get(id=user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="用户不存在。",
        )
    user = await UserService(db).remove(id=user_id)
    return user 