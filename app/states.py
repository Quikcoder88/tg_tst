from aiogram.fsm.state import State, StatesGroup


class Add(StatesGroup):  # программа добавления траты
    sum = State()
    description = State()


class Get(StatesGroup):  # программа получения списка трат
    year = State()
    month = State()
