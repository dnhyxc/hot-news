from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

# 创建异步引擎
ASYNC_DATABASE_URL = "mysql+aiomysql://root:123456@127.0.0.1:3101/news_app?charset=utf8"
async_engine = create_async_engine(
	ASYNC_DATABASE_URL,
	echo=True, # 打印日志
	pool_size=10, # 连接池大小
	max_overflow=20, # 连接池溢出时最大连接数
)

# 创建异步会话工厂
AsyncSessionLocal = async_sessionmaker(
	bind=async_engine, # 绑定数据库引擎
	class_=AsyncSession, # 指定会话类，默认为 Session，设置为 AsyncSession 后，会话类变为异步会话类
	expire_on_commit=False # 提交后会话不过期，不会重新查询数据库
)

# 依赖项，用于获取数据库会话
async def get_db():
	async with AsyncSessionLocal() as session:
		try:
			yield session # 返回数据库会话给路由处理函数
			# 当前会话的所有操作执行完才会 commit
			await session.commit() # 提交事务
		except:
			await session.rollback() # 有异常，回滚事务
			raise
		finally:
			await session.close() # 关闭会话
