from calculator_controller import CalculatorController
from calculator_ui import CalculatorUI

controller = CalculatorController()
ui = CalculatorUI(controller)
controller.ui = ui
ui.render_display()
