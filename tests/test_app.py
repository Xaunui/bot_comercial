import pytest
from aiogram.enums import ParseMode

from src.app import command_help_handler, command_start_handler, echo_handler


@pytest.mark.asyncio
async def test_command_help_handler(message):
    await command_help_handler(message)

    message.answer.assert_awaited_once()
    args, kwargs = message.answer.await_args
    assert "Bot de Teste" in args[0]
    assert kwargs["parse_mode"] is ParseMode.MARKDOWN_V2


@pytest.mark.asyncio
async def test_command_start_handler(message, mocker):
    await command_start_handler(message)

    assert message.answer.await_args_list == [
        mocker.call("Hello, <b>Wesley</b>!"),
        mocker.call("Olá, <b>Wesley</b>!"),
        mocker.call("/help para mais informações"),
    ]


@pytest.mark.asyncio
async def test_echo_handler(message):
    await echo_handler(message)

    message.answer.assert_awaited_once_with(
        "Esse bot é um template em desenvolvimento, digita /help para mais informações."
    )


@pytest.mark.asyncio
async def test_echo_handler_answers_nice_try_on_type_error(message, mocker):
    message.answer = mocker.AsyncMock(side_effect=[TypeError, None])

    await echo_handler(message)

    assert message.answer.await_args_list == [
        mocker.call(
            "Esse bot é um template em desenvolvimento, digita /help para mais informações."
        ),
        mocker.call("Nice try!"),
    ]
