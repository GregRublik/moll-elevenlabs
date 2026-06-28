from aiohttp import ClientSession
from typing import Literal, Optional

from config import settings
from constants import BitrixSudozvonConstants


class BitrixService:

    def __init__(
            self,
            http_session: ClientSession,
            fields
    ):
        self.http_session = http_session
        self.fields = fields

    async def _request(self, method, url, params, json):
        return await self.http_session.request(
            method=method,
            url=url,
            params=params,
            json=json,
        )

    async def send_request(
        self,
        endpoint: str,
        method: Literal['get', 'post'] = 'post',
        params: Optional[dict] = None,
        json: Optional[dict] = None,
    ) -> dict:
        url = f"{settings.bitrix.webhook_url}/{endpoint}.json"

        response = await self._request(
            method=method,
            url=url,
            params=params,
            json=json
        )
        return await response.json()

    async def get_fields(self):
        response = await self.send_request(
            "crm.item.fields",
            json={
                "entityTypeId": self.fields.entity_type_id
            }
        )
        return response


class BitrixSudozvonService(BitrixService):

    def __init__(self, http_session: ClientSession):
        super().__init__(
            http_session=http_session,
            fields=BitrixSudozvonConstants
        )

    async def change_one(self, entity_id: int, fields: dict[str, str]):
        response = await self.send_request(
            "crm.item.update",
            json={
                "entityTypeId": self.fields.entity_type_id,
                "id": entity_id,
                "fields": fields
            }
        )
        return response

    async def get_all(self, start: Optional[int] = 0):
        response = await self.send_request(
            "crm.item.list",
            json={
                "entityTypeId": self.fields.entity_type_id,
                "select": [
                    "id",
                    self.fields.stage_id,
                    self.fields.date_application,
                    self.fields.sposob,
                    self.fields.application_type,
                    self.fields.what_ask,
                    self.fields.fio,
                    self.fields.court_name,
                    self.fields.address,
                    self.fields.delo_num,
                    self.fields.uid,
                    self.fields.phone,
                    self.fields.counter,
                ],
                "filter": {
                    "ID": 786,
                    # "stageId": "DT1150_170:NEW", # только те которые на первой стадия (для тестов скрыл)
                },
                "start": start
            }
        )
        try:
            return response["result"]["items"]
        except KeyError:
            print(f"error response: {response}")
            raise

    async def get_by_stage(self, stage_id: str, start: Optional[int] = 0):
        response = await self.send_request(
            "crm.item.list",
            json={
                "entityTypeId": self.fields.entity_type_id,
                "select": [
                    "id",
                    self.fields.stage_id,
                    self.fields.conversation_id,
                    self.fields.date_application,
                    self.fields.sposob,
                    self.fields.application_type,
                    self.fields.what_ask,
                    self.fields.fio,
                    self.fields.court_name,
                    self.fields.address,
                    self.fields.delo_num,
                    self.fields.uid,
                    self.fields.phone,
                    self.fields.counter,
                ],
                "filter": {
                    "stageId": stage_id,
                },
                "start": start
            }
        )
        try:
            return response["result"]["items"]
        except KeyError:
            print(f"error response: {response}")
            raise

    async def find_by_element_id(
            self, element_id: int
    ):
        response = await self.send_request(
            "crm.item.list",
            json={
                "entityTypeId": self.fields.entity_type_id,
                "select": ["ID", self.fields.element_id],
                "filter": {
                    self.fields.element_id: element_id
                },
                "useOriginalUfNames": "N"
            }
        )
        return response
