from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons
from database import db


class DeleteProducts(StatesGroup):
    confirm = State()


router_fsm_delete = Router()


@router_fsm_delete.callback_query(F.data.startswith('delete:'))
async def delete_start(call: CallbackQuery, state: FSMContext):
    product_id = call.data.split(':')[1]

    await state.update_data(product_id=product_id)
    await state.set_state(DeleteProducts.confirm)

    await call.message.answer(
        f'Вы действительно хотите удалить товар {product_id}?',
        reply_markup=buttons.delete_confirm
    )
    await call.answer()


@router_fsm_delete.callback_query(DeleteProducts.confirm, F.data == 'confirm_delete')
async def delete_confirm(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()

    await db.delete_product_db(data['product_id'])

    await call.message.edit_text('Товар успешно удалён')
    await state.clear()
    await call.answer()


@router_fsm_delete.callback_query(DeleteProducts.confirm, F.data == 'cancel_delete')
async def delete_cancel(call: CallbackQuery, state: FSMContext):
    await call.message.edit_text('Удаление отменено')
    await state.clear()
    await call.answer()