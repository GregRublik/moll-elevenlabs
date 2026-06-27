from pydantic_settings import BaseSettings, SettingsConfigDict

class BitrixSettings(BaseSettings):
    webhook_url: str
    url: str

    model_config = SettingsConfigDict(env_prefix="BITRIX_", env_file=".env", extra="ignore")


class ElevenlabsSettings(BaseSettings):
    url: str
    agent_id: str
    phone_number_id: str
    api_key: str

    model_config = SettingsConfigDict(env_prefix="ELEVENLABS_", env_file=".env", extra="ignore")

class SIPSettings(BaseSettings):
    pass

class Settings(BaseSettings):
    bitrix: BitrixSettings
    sip: SIPSettings
    elevenlabs: ElevenlabsSettings


settings = Settings(
    bitrix=BitrixSettings(),
    sip=SIPSettings(),
    elevenlabs=ElevenlabsSettings(),
)
