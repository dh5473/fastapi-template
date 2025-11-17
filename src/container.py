from dotenv import load_dotenv
from dependency_injector import containers
from dependency_injector.providers import Configuration, Singleton

from src.common.openai_client import OpenAIClient
from src.users.repository import UserRepository
from src.users.service import UserService
from src.settings import Settings


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "src.users.controller",
        ]
    )

    # Load environment variables
    load_dotenv()
    config = Configuration()
    config.from_dict(Settings().model_dump())

    # async supabase client
    # supabase = Singleton(
    #     acreate_client,
    #     supabase_url=config.SUPABASE_URL(),
    #     supabase_key=config.SUPABASE_KEY(),
    #     options=ClientOptions(
    #         schema="public",
    #     ),
    # )

    # AI 클라이언트
    openai_client = Singleton(
        OpenAIClient,
        openai_api_key=config.OPENAI_API_KEY(),
    )

    user_repository = Singleton(
        UserRepository,
    )
    user_service = Singleton(
        UserService,
        repository=user_repository,
    )
