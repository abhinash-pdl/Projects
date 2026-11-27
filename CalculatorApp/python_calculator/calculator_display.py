from abc import ABC, abstractmethod

class CalculatorDisplay(ABC):
    @abstractmethod
    def update_display(self, text):
        pass

    @abstractmethod
    def update_preview(self, text):
        pass

    @abstractmethod
    def show_error(self, message):
        pass

    @abstractmethod
    def render_display(self):
        pass
