import asyncio

from aiohttp import ClientSession
from services.bitrix import BitrixSudozvonService
from services.elevenlabs import ElevenlabsService
from constants import PAUSE_BETWEEN_CALLS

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
        elements = await self.sudozvon_service.get_all()
        await asyncio.gather(*[self.process_single_element(element) for element in elements])


    async def process_single_element(self, element):
        print(element)

        variants = [
            "Заседание назначено на какую-то конкретную дату",
            "Заседание прошло",
            "Заявление возвращено",
            "Заявление отклонено",
            "Вынесен судебный приказ",
            "Заседание еще не назначено",
            "Заседание уже состоялось",
            "Вынесено решение",
            "Информации пока нет, необходимо позвонить позднее",
            "Это неверный судебный участок",
            "Нужно перезвонить по другому номеру",
            "Нужно перезвонить в другое время"
        ]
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
                    }
                )
            else:
                await self.sudozvon_service.change_one(
                    element.get("id"),
                    {
                        self.sudozvon_service.fields.counter: str(counter),
                    }
                )
            await asyncio.sleep(PAUSE_BETWEEN_CALLS)

        # response = await self.elevenlabs_service.get_conversation("conv_0301kw4pte4kejktccsgg2k777mw")
        # print(response)