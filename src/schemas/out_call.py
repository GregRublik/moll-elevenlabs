from pydantic import BaseModel

class OutCall(BaseModel):
    phone: str

    date_application: str
    sposob: str
    application_type: str
    what_ask: str
    ishod_variant: str
    fio: str
    court_name: str
    address: str
    delo_num: str
    uid: str