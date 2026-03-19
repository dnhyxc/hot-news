# from passlib.context import CryptContext
#
# # 创建密码上下文
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# # 密码加密
# def get_hash_password(password: str):
# 	print("get_hash_password", password)
# 	return pwd_context.hash(password)

import bcrypt

def get_hash_password(password: str):
	# 生成盐并哈希密码
	salt = bcrypt.gensalt()
	hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
	return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str):
	# 验证密码
	return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
