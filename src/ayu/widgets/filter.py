from textual.binding import Binding
from textual.message import Message
from textual.containers import Horizontal
from textual.reactive import reactive
from textual.widgets import Button, Rule

from rich.text import Text
from textual_slidecontainer import SlideContainer
from textual_tags import Tags, Tag, TagInput


class TreeFilter(SlideContainer):
    test_results_ready: reactive[bool] = reactive(False, init=False)
    markers: reactive[list[str]] = reactive([])

    def __init__(self, *args, **kwargs):
        super().__init__(
            slide_direction="down",
            floating=False,
            start_open=False,
            duration=0.5,
            *args,
            **kwargs,
        )



class ResultFilter(Horizontal):
    test_results_ready: reactive[bool] = reactive(False, init=False)




class FilterButton(Button):
    """Button for filtering the TestTree"""

    filter_is_active: reactive[bool] = reactive(True)




class MarkersFilter(Tags):
    markers: reactive[list[str]] = reactive([])
    BINDINGS = [Binding("f", "mark_tests_with_markers", "⭐ Mark")]

    class Marked(Message):
        def __init__(self, current_tag: Tag) -> None:
            self.current_tag = current_tag
            super().__init__()




        # self.notify(f'unselected: {self.unselected_tags}')
        # self.selected_tags = set(self.markers)
        # await super().watch_tag_values()
        # super().watch_allow_new_tags()
