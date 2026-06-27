from config import settings
from aiohttp import ClientSession
from schemas.out_call import OutCall

class ElevenlabsService:

    def __init__(self, session: ClientSession, base_url: str = settings.elevenlabs.url):
        self.base_url = base_url
        self.session: ClientSession = session

    async def outbound_call(self, out_call: OutCall):
        endpoint = "v1/convai/sip-trunk/outbound-call"
        response = await self.session.post(
            f"{self.base_url}{endpoint}",

            headers={
            "xi-api-key": settings.elevenlabs.api_key,
            "Content-Type": "application/json"
            },

            json={
                "agent_id": settings.elevenlabs.agent_id,
                "agent_phone_number_id": settings.elevenlabs.phone_number_id,
                "to_number": out_call.phone,
                "conversation_initiation_client_data": {
                    "type": "conversation_initiation_client_data",
                    "dynamic_variables": {
                        "date_application": out_call.date_application,
                        "sposob": out_call.sposob,
                        "application_type": out_call.application_type,
                        "what_ask": out_call.what_ask,
                        "ishod_variant": out_call.ishod_variant,
                        "fio": out_call.fio,
                        "court_name": out_call.court_name,
                        "address": out_call.address,
                        "delo_num": out_call.delo_num,
                        "uid": out_call.uid,
                    }
                }
            }
        )
        if 200 == response.status:
            return await response.json()
        return await response.json()

    async def get_conversation(self, conversation_id: str):
        endpoint = f"v1/convai/conversations/{conversation_id}"
        response = await self.session.get(
            f"{self.base_url}{endpoint}",
            headers={
                "xi-api-key": settings.elevenlabs.api_key,
            },
        )
        if 200 == response.status:
            return await response.json()
        return await response.json()

