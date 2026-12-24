import asyncio
import logging
import sys
from os import getenv
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Bot token can be obtained via https://t.me/BotFather
TOKEN = getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError(
        "Coloque um token do bot em .env, se obtem um bot acessando esse link https://t.me/BotFather"
    )

# URLs (Obrigatório somente no)
LINK_WHATSAPP = getenv("LINK_WHATSAPP")
LINK_TELEGRAM = getenv("LINK_TELEGRAM")
LINK_DISCORD = getenv("LINK_DISCORD")


# Função para extrair os URLs em cada comando/callback
def build_social_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    if LINK_WHATSAPP:
        kb.button(text="📱 WhatsApp", url=LINK_WHATSAPP)
    if LINK_TELEGRAM:
        kb.button(text="✈️ Telegram", url=LINK_TELEGRAM)
    if LINK_DISCORD:
        kb.button(text="🎮 Discord", url=LINK_DISCORD)
    kb.adjust(1)
    return kb.as_markup()


# All handlers should be attached to the Router (or Dispatcher)

dp = Dispatcher()
logger = logging.getLogger(__name__)

# Configuração de texto de cada palavra
TEXTO_COMO_FUNCIONA = "\n".join(
    [
        r"1\. Você paga no Pix",
        r"2\. Explica como deseja o bot",
        r"3\. Nós desenvolvemos o teu bot",
        r"4\. A gente comunica que terminamos o seu bot e daremos um link para testar",
        r"5\. Se estiver satisfeito, daremos acesso ao bot para que possa adicionar em um ou mais grupos",
        r"6\. Se tiver algo de errado corrigimos, se quiser algo a mais colocamos",
        r"7\. Pronto\! Você paga só por R$20/mês no pix e daremos suporte à implementação incluído, desenvolvimento sob consulta e hospedagem 24h",
    ]
)

TEXTO_PRECOS = "\n".join(
    [
        r"Por R$ 20/mês você obtem suporte à implementação incluído e desenvolvimento sob consulta via pix",
        "",
        r"👤 *Wesley* — _Desenvolvedor_",
        "",
        r"📞 Contato:",
        r"`12988752115`",
    ]
)

TEXTO_CONTRATAR = "Indisponível"


# Comando start
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    texto = "\n".join(
        [
            r"🤖 *Bot de Teste* \(versão `v0\.1\.1`\)",
            "",
            r"Desenvolvemos seu bot sob medida e cuidamos da hospedagem no servidor, com suporte completo para implantação e atualizações\.",
            "",
            r"Menu de comandos:",
            r"/precos: Menu de preços",
            r"/como\_funciona: Explicação do funcionamento",
            r"/help e /ajuda: Menu de comandos",
            r"/contratar: Por R$20/mês fazemos o teu bot junto com serviço de hospedagem",
        ]
    )

    # Botões inline
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 Preços", callback_data="precos")
    builder.button(text="⚙️ Como funciona", callback_data="como_funciona")
    builder.button(text="🚀 Quero contratar", callback_data="contratar")
    builder.adjust(3)  # 3 botões por linha

    await message.answer(
        texto,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=builder.as_markup(),
    )
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} usou o comando start no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Comando precos
@dp.message(Command("precos"))
async def command_prices_handler(message: Message) -> None:
    await message.answer(TEXTO_PRECOS, parse_mode=ParseMode.MARKDOWN_V2)
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} usou o comando precos no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Comando como_funciona
@dp.message(Command("como_funciona"))
async def command_operation_handler(message: Message) -> None:
    await message.answer(TEXTO_COMO_FUNCIONA, parse_mode=ParseMode.MARKDOWN_V2)
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} usou o comando como_funciona no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Comando contratar
@dp.message(Command("contratar"))
async def command_hire_handler(message: Message) -> None:
    await message.answer(TEXTO_CONTRATAR, parse_mode=ParseMode.MARKDOWN_V2)
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} usou o comando contratar no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Comando ajuda/help
@dp.message(Command("help", "ajuda"))
async def command_help_handler(message: Message) -> None:
    texto = "\n".join(
        [
            r"Menu de comandos:",
            r"/precos: Preços",
            r"/como\_funciona: Explicação do funcionamento",
            r"/help e /ajuda: Esse menu",
            r"/contratar: Por R$20/mês fazemos o teu bot junto com serviço de hospedagem",
        ]
    )

    # botões inline
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 Preços", callback_data="precos")
    builder.button(
        text="⚙️ Como funciona",
        callback_data="como_funciona",
    )
    builder.button(text="🚀 Quero contratar", callback_data="contratar")
    builder.adjust(3)  # 3 botões por linha

    await message.answer(
        texto,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=builder.as_markup(),
    )
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} usou o comando ajuda ou help no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Comando inválido
@dp.message()
async def echo_handler(message: Message) -> None:
    """
    Handler will forward receive a message back to the sender

    By default, message handler will handle all message types (like a text, photo, sticker etc.)
    """
    texto = r"Esse comando não foi encontrado, acesse o menu de comandos para ver todos os comandos ou use os botões abaixo"

    # botões inline
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 Preços", callback_data="precos")
    builder.button(
        text="⚙️ Como funciona",
        callback_data="como_funciona",
    )
    builder.button(text="🚀 Quero contratar", callback_data="contratar")
    builder.adjust(3)  # 3 botões por linha

    await message.answer(
        texto,
        parse_mode=None,
        reply_markup=builder.as_markup(),
    )
    logger.info(
        f"O usuário {message.from_user.full_name} com ID {message.from_user.id} digitou um comando inválido no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Callback do botão "Preços"
@dp.callback_query(F.data == "precos")
async def on_precos_callback(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        TEXTO_PRECOS,
        parse_mode=ParseMode.MARKDOWN_V2,
    )
    logger.info(
        f"O usuário {callback.from_user.full_name} com ID {callback.from_user.id} clicou em Preços no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Callback do botão "Como funciona"
@dp.callback_query(F.data == "como_funciona")
async def on_operation_callback(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        TEXTO_COMO_FUNCIONA,
        parse_mode=ParseMode.MARKDOWN_V2,
    )
    logger.info(
        f"O usuário {callback.from_user.full_name} com ID {callback.from_user.id} clicou em Como Funciona no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


# Callback do botão "Contratar"
@dp.callback_query(F.data == "contratar")
async def on_hire_callback(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        TEXTO_CONTRATAR,
        parse_mode=ParseMode.MARKDOWN_V2,
    )
    logger.info(
        f"O usuário {callback.from_user.full_name} com ID {callback.from_user.id} clicou em Quero Contratar no horário: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}"
    )


async def main() -> None:
    # Initialize Bot instance with default bot properties which will be passed to all API calls
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    # And the run events dispatching
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
