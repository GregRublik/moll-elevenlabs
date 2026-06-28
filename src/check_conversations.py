from services.orchestrator import OrchestratorService
from asyncio import run
from utils.session_manager import SessionManager
from aiohttp import ClientSession


async def main():
    session: ClientSession = await SessionManager.get_session()
    try:
        orchestrator = OrchestratorService(session)
        await orchestrator.process_conversations()
    finally:
        await SessionManager.close_session()


if __name__ == "__main__":
    run(main())
