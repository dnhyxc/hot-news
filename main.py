from fastapi import FastAPI
from routers import news
from routers import users
from fastapi.middleware.cors import CORSMiddleware
from utils.exception_handlers import register_exception_handlers

app = FastAPI()

# 注册全局异常处理
register_exception_handlers(app)

origins = [
	"http://localhost",
	"http://localhost:5173"
]

# 注册中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # 允许的源
    allow_credentials=True, # 允许携带 Cookie
    allow_methods=["*"], # 允许的请求方法
    allow_headers=["*"], # 允许的请求头
)

@app.get("/")
async def root():
	return {"message": "Hello World"}

# 挂载新闻路由
app.include_router(news.router)
app.include_router(users.router)

