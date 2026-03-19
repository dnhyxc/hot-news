import uuid
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.users import User, UserToken
from schemas.users import UserRequest
from utils import security


# 根据用户名获取用户
async def get_user_by_username(db: AsyncSession, username: str):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

# 创建用户
async def create_user(db: AsyncSession, user_data: UserRequest):
    # 密码加密再存入数据库
    hashed_password = security.get_hash_password(user_data.password)
    user = User(username=user_data.username, password=hashed_password)
    db.add(user)
    await db.commit()
    # 从数据库读回最新的 user，确保获取到的是最新的 user 数据，因为可能 user 表中某些字段没有值，现在设置了值
    await db.refresh(user)
    return user

# 生成 token
async def create_token(db: AsyncSession, user_id:int):
    # 生成 token + 设置过期时间 -> 查询数据库当前用户是否有 Token -> 有：更新，没有则添加
    token = str(uuid.uuid4())
    # 设置过期时间
    # timedelta(days=7, hours=2, minutes=30, seconds=10) 表示7天2两小时30分钟10秒后过期
    expires_at = datetime.now() + timedelta(days=7)
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()
    if user_token:
        user_token.token = token
        user_token.expires_at = expires_at
    else:
        user_token = UserToken(user_id=user_id, token=token, expires_at=expires_at)
        db.add(user_token)
        await db.commit()

    return token