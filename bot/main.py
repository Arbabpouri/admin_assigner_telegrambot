import asyncio
from telethon import TelegramClient
from telethon import events
from telethon.custom import Message
from telethon.tl import functions
from telethon.tl import types
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, SecretStr
from pathlib import Path



class Settings(BaseSettings):
    
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )
    
    SESSION_PATH: Path = Field(..., alias='SESSION_PATH')
    SESSION_NAME: SecretStr = Field(..., alias='SESSION_NAME')
    API_ID: int = Field(..., alias='API_ID')
    API_HASH: SecretStr = Field(..., alias='API_HASH')
    BOT_TOKEN: SecretStr = Field(..., alias='BOT_TOKEN')
    CHANNEL_ID: int = Field(..., alias='CHANNEL_ID')
    SET_ADMIN_COMMAND: SecretStr = Field(..., alias='SET_ADMIN_COMMAND')


settings = Settings()

client: TelegramClient = TelegramClient(
    session=settings.SESSION_PATH / settings.SESSION_NAME.get_secret_value(),
    api_id=settings.API_ID,
    api_hash=settings.API_HASH.get_secret_value(),
)


@client.on(event=events.NewMessage(
    incoming=True, outgoing=False, 
    func=lambda e: e.is_private and e.message.message == settings.SET_ADMIN_COMMAND.get_secret_value()),
)
async def set_admin_handler(event: Message) -> None:
    
    try:
        
        try:
            participant = await client(
                functions.channels.GetParticipantRequest(
                    channel=types.PeerChannel(channel_id=settings.CHANNEL_ID),
                    participant=bot_info,
                )
            )
        except Exception as e:
            await event.reply('bot is not in channel.')
            return
        
        rights = getattr(participant.participant, 'admin_rights', None)
        
        if not rights:
            await event.reply('bot is not admin in channel.')
            return
        
        try:
            
            client(functions.channels.EditAdminRequest(
                channel=types.PeerChannel(channel_id=settings.CHANNEL_ID),
                user_id=event.sender_id,
                admin_rights=rights,
                rank='Admin',
            ))
            
            await event.reply('user prompted.')
        
        except Exception as e:
            await event.reply('Error :', str(e))
            return
    
    
    except Exception as e:
        await event.reply('Error :', str(e))
    
    finally:
        raise events.StopPropagation


async def main() -> None:
    global bot_info
    
    await client.start(bot_token=settings.BOT_TOKEN.get_secret_value())
    bot_info = await client.get_me()
    
    await client.run_until_disconnected()
    


if __name__ == '__main__':
   loop = asyncio.get_event_loop()
   loop.run_until_complete(main())
