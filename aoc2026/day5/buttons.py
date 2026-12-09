from abc import ABC, abstractmethod


class Button(ABC):
    def __init__(self, value: int):
        self._value = value

    @abstractmethod
    def press(self, screen: int) -> int:
        pass


class NumberButton(Button):
    def press(self, screen: int) -> int:
        return 10 * screen + self._value


class MultiplyButton(Button):
    def press(self, screen: int) -> int:
        return screen * self._value


class DivideButton(Button):
    def press(self, screen: int) -> int:
        return screen // self._value


class ReplaceButton(Button):
    def __init__(self, value: int, value2: int):
        super().__init__(value)
        self._value2 = value2

    def press(self, screen: int) -> int:
        screen_str = str(screen)
        replaced = screen_str.replace(str(self._value), str(self._value2))
        return int(replaced)


class OctalButton(Button):
    def __init__(self):
        super().__init__(0)

    def press(self, screen: int) -> int:
        return int(oct(screen)[2:])


class BkspButton(Button):
    def __init__(self):
        super().__init__(0)

    def press(self, screen: int) -> int:
        return screen // 10


def str_to_button(s: str) -> Button:
    if s.startswith("["):
        s = s[1:]

    if s.endswith("]"):
        s = s[:-1]

    if s.isnumeric():
        return NumberButton(int(s))
    elif s.startswith("*"):
        return MultiplyButton(int(s[1:]))
    elif s.startswith("/"):
        return DivideButton(int(s[1:]))
    elif "->" in s:
        left, right = s.split("->")
        return ReplaceButton(int(left), int(right))
    elif s == "oct":
        return OctalButton()
    elif s == "bksp":
        return BkspButton()
    else:
        raise ValueError(f"Invalid button string: {s}")
