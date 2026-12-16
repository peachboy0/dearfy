from enum import Enum

from typing_extensions import Any, Callable, ClassVar, Generator, Iterable, Iterator, TypeAlias  # noqa: UP035

from dearfy.action import (
    Action,
    ActionBlockMode,
    ActionBlockModeLiteral,
    ActionCallMode,
    ActionCallModeLiteral,
    Actioner,
    ActionGroup,
    ActionName,
)
from dearfy.base import DOMNode, Item
from dearfy.font import Font
from dearfy.typing import Color, DearfyObject, FilePath, Tag
from dearfy.widgets import *

# ! Types

class AppState(Enum):
    NONE = 0
    PREPARING = 1
    PREINIT = 2
    INIT = 3
    POSTINIT = 4
    RUNNING = 5

ComposeResult: TypeAlias = Iterator[Item]
ComposeMethod: TypeAlias = Callable[[], Iterator[Item]]
Composable: TypeAlias = Item | ComposeResult | Generator[Item, Any, Any] | Iterable[Item] | ComposeMethod

# ! App Base Class

class App(DOMNode):
    """Base class for describing an application."""

    _actioner: ClassVar[Actioner]
    _gkwagrs: dict[str, dict[str, Any]]
    _state: AppState
    _node_children: list[Item]

    def __init__(
        self,
        title: str = 'Dearfy Viewport',
        small_icon: FilePath | None = None,
        large_icon: FilePath | None = None,
        width: int = 1280,
        height: int = 800,
        x_pos: int = 100,
        y_pos: int = 100,
        min_width: int = 250,
        max_width: int = 10000,
        min_height: int = 250,
        max_height: int = 10000,
        resizable: bool = True,
        vsync: bool = True,
        always_on_top: bool = False,
        decorated: bool = True,
        clear_color: Color = (0, 0, 0, 255),
        disable_close: bool = False,
        minimized: bool = False,
        maximized: bool = False
    ) -> None:
        """Base class for describing an application.

        Args:
            title (str, optional): Sets the title of the viewport. Defaults to 'Dearfy Viewport'.
            small_icon (FilePath | None, optional): Sets the small icon that is found in the viewport's decorator bar. Must be *.ico on Windows and either *.ico or *.png on Mac. Defaults to None.
            large_icon (FilePath | None, optional): Sets the large icon that is found in the task bar while the app is running. Must be *.ico on Windows and either *.ico or *.png on Mac. Defaults to None.
            width (int, optional): Sets the width of the drawable space on the viewport. Defaults to 1280.
            height (int, optional): Sets the height of the drawable space on the viewport. Defaults to 800.
            x_pos (int, optional): Sets X position the viewport will be drawn in screen coordinates. Defaults to 100.
            y_pos (int, optional): Sets Y position the viewport will be drawn in screen coordinates. Defaults to 100.
            min_width (int, optional): Applies a minimuim limit to the width of the viewport. Defaults to 250.
            max_width (int, optional): Applies a maximum limit to the width of the viewport. Defaults to 10000.
            min_height (int, optional): Applies a minimuim limit to the height of the viewport. Defaults to 250.
            max_height (int, optional): Applies a maximum limit to the height of the viewport. Defaults to 10000.
            resizable (bool, optional): Enables and Disables user ability to resize the viewport. Defaults to True.
            vsync (bool, optional): Enables and Disables the renderloop vsync limit. Vsync frame value is set by refresh rate of display. Defaults to True.
            always_on_top (bool, optional): Forces the viewport to always be drawn ontop of all other viewports. Defaults to False.
            decorated (bool, optional): Enabled and disabled the decorator bar at the top of the viewport. Defaults to True.
            clear_color (Color, optional): Sets the color of the back of the viewport. Defaults to (0, 0, 0, 255).
            disable_close (bool, optional): Disables the viewport close button. Can be used with set_exit_callback. Defaults to False.
            minimized (bool, optional): Sets the state of the viewport to minimized. Defaults to False.
            maximized (bool, optional): Sets the state of the viewport to maximized. Defaults to False.
        """

    @property
    def title(self) -> str: ...
    @property
    def width(self) -> int: ...
    @property
    def height(self) -> int: ...
    @property
    def max_width(self) -> int: ...
    @property
    def max_height(self) -> int: ...
    @property
    def clear_color(self) -> Color: ...
    @property
    def client_width(self) -> int: ...
    @property
    def client_height(self) -> int: ...
    @property
    def pos(self) -> tuple[float, float]: ...
    @property
    def vsync(self) -> bool: ...
    @property
    def resizable(self) -> bool: ...
    @property
    def always_top(self) -> bool: ...
    @property
    def decorated(self) -> bool: ...
    
    def compose(self) -> ComposeResult: ...

    @staticmethod
    def _dearfy_object_init(app: App, obj: DearfyObject) -> None: ...

    def __dearfy_compose__(self) -> None:
        """Interface layout method."""
    def __dearfy_preparing__(self) -> None: ...
    def __dearfy_preinit__(self) -> None: ...
    def __dearfy_init__(self) -> None: ...
    def __dearfy_postinit__(self) -> None: ...

    def is_state_walked(self, state: AppState) -> bool: ...

    def before_compose(self) -> None:
        """Called before compose."""

    def on_ready(self) -> None:
        """Called after full initialization, before the main loop starts."""

    def on_preparing(self) -> None:
        """Called before initialization, when the context has NOT yet been created."""

    def on_init(self) -> None:
        """Called during initialization."""
    
    def after_init(self) -> None:
        """Called after initialization (postinit)."""

    def before_init(self) -> None:
        """Called before initialization, but after the context has ALREADY been created."""

    def get_item(self, tag: Tag) -> Item: ...
    def get_items(self, tags: Iterable[Tag], /) -> Iterator[Item]: ...
    def search_item(self, mask_tag: str) -> Item: ...
    def search_items(self, mask_tag: str) -> Iterator[Item]: ...

    def push_item_to(self, obj: Composable, *, parent: Tag | None = None) -> None: ...
    def push_item(self, obj: Composable) -> None: ...

    def set_primary_window(self, window: Tag | Window, value: bool) -> None: ...
    
    def bind_font(self, font: Tag | Font) -> None: ...
    def bind_item_font(self, item: Tag | Item, font: Tag | Font) -> None: ...
    def set_font_scale(self, scale: float) -> None: ...
    def get_active_window(self) -> Window: ...
    def set_large_icon(self, src: FilePath) -> None: ...
    def set_small_icon(self, src: FilePath) -> None: ...

    def show_font_manager(self) -> None:
        """Shows a debug tool for the font manager."""
    def show_about(self) -> None:
        """Shows the standard about window."""
    def show_metrics(self) -> None:
        """Shows the standard metrics window."""
    def show_item_registry(self) -> None:
        """Shows the item hierarchy of your application."""
    def show_debug(self) -> None:
        """Shows the standard debug window."""
    def show_style_editor(self) -> None:
        """Shows the standard style editor window."""

    def run(self) -> None: ...
    def stop(self) -> None: ...

def action(
    name: str,
    group: str='main',
    callmode: ActionCallModeLiteral | ActionCallMode = ActionCallMode.MANY,
    blockmode: ActionBlockModeLiteral | ActionBlockMode = ActionBlockMode.NONE,
    blocks: Iterable[ActionName | tuple[ActionName, ActionGroup]]=[],
    threaded: bool=False,
) -> Action:
    ...