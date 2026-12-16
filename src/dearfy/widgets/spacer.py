import dearpygui.dearpygui as dpg
from typing_extensions import Unpack

from dearfy.base import Heightable, Indentable, Item, ItemKwargs, Positional, Showable, Widthable
from dearfy.field import field
from dearfy.functions import get_method_needed
from dearfy.typing import Position, Tag
from dearfy.validator import ValidateKwargsAction

# ! Spacer Item Class

class Spacer(Item, Widthable, Heightable, Indentable, Showable, Positional):
    REFERENCE_METHOD = dpg.add_spacer
    VALIDATORS_KWARGS = (ValidateKwargsAction, )

    def __init__(self,
        width: int = 0,
        height: int = 0,
        indent: int = -1,
        parent: Tag | None = None,
        before: Tag | None = None,
        show: bool = True,
        pos: Position | None = None,
        **kwargs: Unpack[ItemKwargs]
    ) -> None:
        super().__init__(
            width=width,
            height=height,
            indent=indent,
            parent=field(parent, 0),
            before=field(before, 0),
            show=show,
            pos=field(pos, default_factory=list),
            **kwargs
        )

    def __dearfy_init__(self) -> None:
        kwargs = get_method_needed(dpg.add_spacer, **self._config)
        self._config['tag'] = dpg.add_spacer(**kwargs)
        super().__dearfy_init__()