import datetime
import os
import queue
import sys
import threading
import traceback
import typing
from pathlib import Path

from PySide6 import QtCore

from lms.flowchart.msbf import MSBF
from lms.flowchart.msbfio import write_msbf_path


class TaskQueue(queue.Queue):
    def __init__(self):
        super().__init__()
        t = threading.Thread(target=self._thread_func)
        t.daemon = True
        t.start()

    def add_task(self, task):
        self.put(task)

    def _thread_func(self):
        while True:
            item = self.get()
            item()
            self.task_done()


class AutoSaveSystem(QtCore.QObject):
    autoSaveSuccessful = QtCore.Signal(str)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._save_dir: typing.Optional[Path] = None
        save_dir = QtCore.QStandardPaths.writableLocation(
            QtCore.QStandardPaths.AppLocalDataLocation
        )
        if not save_dir:
            return
        self._save_dir = Path(save_dir)
        self._save_dir.mkdir(parents=True, exist_ok=True)
        self._queue = TaskQueue()
        self.reset()

    def get_directory(self) -> typing.Optional[Path]:
        return self._save_dir

    def reset(self) -> None:
        if not self._save_dir:
            return

        self._queue.join()
        self._current_save_idx = 0

    def save(self, msbf: MSBF, msbf_path: str) -> None:
        if not self._save_dir or msbf_path is None:
            return

        def do_write():
            if not msbf or not self._save_dir:
                return
            time_stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
            path = (
                self._save_dir / f"{os.path.basename(msbf_path)}_{time_stamp}.bak.msbf"
            )
            try:
                write_msbf_path(str(path), msbf)
                self._current_save_idx = (self._current_save_idx + 1) % 10
                self.autoSaveSuccessful.emit(str(path))
            except:
                sys.stderr.write(
                    f"!!! Autosave failed !!!\n{traceback.format_exc()}\n\n"
                )

        self._queue.add_task(do_write)
