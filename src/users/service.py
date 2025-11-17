from src.users.repository import UserRepository


class UserService:
    def __init__(
        self,
        repository: UserRepository,
    ):
        self.repository = repository

    async def create_user(self):
        return await self.repository.create_user()

    async def get_user(self):
        return await self.repository.get_user()

    async def update_user(self):
        return await self.repository.update_user()

    async def delete_user(self):
        return await self.repository.delete_user()
