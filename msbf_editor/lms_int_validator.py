from PySide6.QtGui import QValidator

from lms.common.field.lms_datatype import LMS_DataType, verify_number_from_datatype


# Custom int validator, to better support LMS_Datatype, and default QIntValidator does not support UInt32
# References: https://forum.qt.io/post/599639 & https://doc.qt.io/qt-6/qvalidator.html
class LMS_Validator(QValidator):
    def __init__(self, datatype: LMS_DataType, parent=None):
        super().__init__(parent)
        self._datatype = datatype

    def validate(self, string: str, position: int) -> tuple[QValidator.State, str, int]:
        if not string:
            return QValidator.State.Intermediate, string, position

        if string == "-" and self._datatype.signed:
            return QValidator.State.Intermediate, string, position

        try:
            verify_number_from_datatype(int(string), self._datatype)
        except ValueError:
            return QValidator.State.Invalid, string, position

        return QValidator.State.Acceptable, string, position
