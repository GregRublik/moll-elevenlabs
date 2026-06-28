import asyncio

from aiohttp import ClientSession
from services.bitrix import BitrixSudozvonService
from services.elevenlabs import ElevenlabsService
from constants import PAUSE_BETWEEN_CALLS, variants, SECOND_STAGE, FIRST_STAGE

from schemas.out_call import OutCall

class OrchestratorService:

    def __init__(
            self,
            session: ClientSession,

    ):
        self.session = session
        self.sudozvon_service: BitrixSudozvonService = BitrixSudozvonService(session)
        self.elevenlabs_service: ElevenlabsService = ElevenlabsService(session)

    async def process(self, ):
        elements = await self.sudozvon_service.get_by_stage(FIRST_STAGE)
        await asyncio.gather(*[self.process_single_element(element) for element in elements])


    async def process_single_element(self, element):
        print(element)

        call_data = OutCall(
            phone=element.get(f"{self.sudozvon_service.fields.phone}"),
            date_application=element.get(f"{self.sudozvon_service.fields.date_application}"),
            sposob=element.get(f"{self.sudozvon_service.fields.sposob}"),
            application_type=element.get(f"{self.sudozvon_service.fields.application_type}"),
            what_ask=element.get(f"{self.sudozvon_service.fields.what_ask}"),
            ishod_variant=f"{[variant for variant in variants]}",
            fio=element.get(f"{self.sudozvon_service.fields.fio}"),
            court_name=element.get(f"{self.sudozvon_service.fields.court_name}"),
            address=element.get(f"{self.sudozvon_service.fields.address}"),
            delo_num=element.get(f"{self.sudozvon_service.fields.delo_num}"),
            uid=element.get(f"{self.sudozvon_service.fields.uid}"),
        )

        counter = int(element.get(f"{self.sudozvon_service.fields.counter}", 0)) # количество уже сделанных попыток

        while counter <= 10:
            counter += 1
            response = await self.elevenlabs_service.outbound_call(call_data)
            if response.get("success"): # на звонок ответили, значит сохраняем conversation_id в битрикс
                await self.sudozvon_service.change_one(
                    element.get("id"),
                    {
                        self.sudozvon_service.fields.conversation_id: response.get("conversation_id"),
                        self.sudozvon_service.fields.counter: str(counter),
                        self.sudozvon_service.fields.stage_id: SECOND_STAGE # меняем стадию на "успешную"
                    }
                )
                break # выходим из цикла
            else:
                await self.sudozvon_service.change_one(
                    element.get("id"),
                    {
                        self.sudozvon_service.fields.counter: str(counter),
                    }
                )
            await asyncio.sleep(PAUSE_BETWEEN_CALLS)


    async def process_conversations(self):
        elements = await self.sudozvon_service.get_by_stage(SECOND_STAGE)
        print(elements)
        for element in elements:
            conversation_id = element.get(f"{self.sudozvon_service.fields.conversation_id}")
            if conversation_id:
                conversation = await self.elevenlabs_service.get_conversation(conversation_id)
                # conversation = await self.elevenlabs_service.get_conversation("conv_0301kw4pte4kejktccsgg2k777mw")

                analysis = conversation.get("analysis", {})
                metadata = conversation.get("metadata", {})
                transcript = conversation.get("transcript", {})

                # Краткая сводка
                data = analysis.get("data_collection_results", {})
                status_claim = data.get("status_of_claim", {}).get("value", "-")
                date_prikaz = data.get("date_of_court_prikaz", {}).get("value", "-")
                dialog = [f"{i.get("role")}: {i.get("message")}" for i in transcript]


                gpt_response = (
                    f"Статус: {status_claim}\n "
                    f"Дата приказа: {date_prikaz}\n "
                    f"Диалог:{dialog}"
                )

                await self.sudozvon_service.change_one(
                    element.get("id"),
                    {
                        self.sudozvon_service.fields.result_call: str(conversation),
                        self.sudozvon_service.fields.gpt_response: gpt_response,
                        self.sudozvon_service.fields.call_time: str(metadata.get("call_duration_secs", "")),
                    }
                )
