"""コマンドがユーザーに値を聞く小さなダイアログ。

ask_choice、ask_number、ask_text、ask_save_path は、ユーザーが取り消すと Cancelled を投げる。
"""

from PySide import QtWidgets

import FreeCADGui

# 寸法と公差の入力で受け付ける値の範囲と、小数の桁数。単位は mm か ° である。
VALUE_RANGE = (-1.0e6, 1.0e6)
DECIMALS = 4


class Cancelled(Exception):
    """ユーザーがダイアログを取り消した。"""


def main_window():
    return FreeCADGui.getMainWindow()


def ask_choice(title, label, choices):
    value, accepted = QtWidgets.QInputDialog.getItem(main_window(), title, label, list(choices), 0, False)
    if not accepted:
        raise Cancelled()
    return value


def ask_number(title, label, default=0.0):
    value, accepted = QtWidgets.QInputDialog.getDouble(
        main_window(), title, label, default, VALUE_RANGE[0], VALUE_RANGE[1], DECIMALS)
    if not accepted:
        raise Cancelled()
    return value


def ask_text(title, label, default=""):
    value, accepted = QtWidgets.QInputDialog.getText(
        main_window(), title, label, QtWidgets.QLineEdit.Normal, default)
    if not accepted:
        raise Cancelled()
    return value.strip()


def ask_yes(title, question):
    answer = QtWidgets.QMessageBox.question(main_window(), title, question)
    return answer == QtWidgets.QMessageBox.Yes


def ask_save_path(title, file_filter):
    path, _selected = QtWidgets.QFileDialog.getSaveFileName(main_window(), title, "", file_filter)
    if not path:
        raise Cancelled()
    return path


def show_error(title, message):
    QtWidgets.QMessageBox.critical(main_window(), title, message)


def show_message(title, message):
    QtWidgets.QMessageBox.information(main_window(), title, message)
