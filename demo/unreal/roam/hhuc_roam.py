"""Mouse and screenshots for the UE 5.9 editor's standalone (-game) tour."""
from datetime import datetime
import os
from pathlib import Path
import subprocess
from time import monotonic

import unreal as u


_tour = None


def start():
    global _tour
    if _tour is None:
        # The tour has one local player. Avoid CDOs and unrelated editor worlds.
        for world in u.ObjectIterator(u.World):
            if not world.get_path_name().startswith("/Game/HHUC/Maps/"):
                continue
            pc = u.GameplayStatics.get_player_controller(world, 0)
            if pc:
                _tour = Tour(pc, world.get_name())
                break
    return _tour


def toggle():
    tour = start()
    if tour:
        tour.set_cursor(not tour.cursor)


def shot():
    tour = start()
    if tour:
        tour.capture()


def folder():
    tour = start()
    if tour:
        tour.open_directory()


class Tour:
    def __init__(self, pc, level):
        self.pc = pc
        self.level = level
        self.directory = Path(os.environ.get("HHUC_SHOTS") or
                              Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent / "Screenshots")
        self.directory.mkdir(parents=True, exist_ok=True)
        self.cursor = False
        self.pending = self.copy_process = self.tick_handle = None
        self.until = 0.
        self.viewport = u.get_engine_subsystem(u.GameViewportSubsystem)
        self.toolbar = self.make_toolbar()
        self.message = self.label("", 13)
        self.message.set_editor_property("justification", u.TextJustify.CENTER)
        self.toast = self.panel(self.message)
        self.toast.set_visibility(u.SlateVisibility.COLLAPSED)
        self.attach(self.toast, 460, 42, 100)
        self.set_cursor(True)

    def make(self, cls):
        return u.new_object(cls, outer=self.pc)

    def label(self, content, size):
        text = self.make(u.TextBlock)
        text.set_text(content)
        font = text.font
        font.size = size
        text.set_font(font)
        text.set_visibility(u.SlateVisibility.HIT_TEST_INVISIBLE)
        return text

    def panel(self, content):
        panel = self.make(u.Border)
        panel.set_brush_color(u.LinearColor(.008, .018, .023, .94))
        panel.set_padding(u.Margin(9, 8, 9, 8))
        panel.set_content(content)
        panel.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_CENTER)
        panel.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER)
        return panel

    def attach(self, widget, width, height, bottom):
        slot = u.GameViewportWidgetSlot()
        anchor = u.Vector2D(.5, 1)
        slot.anchors = u.Anchors(minimum=anchor, maximum=anchor)
        slot.alignment = u.Vector2D(.5, 1)
        slot.offsets = u.Margin(0, -bottom, width, height)
        slot.z_order = 70
        if not self.viewport.add_widget(widget, slot):
            raise RuntimeError("Cannot attach tour controls")

    def make_toolbar(self):
        row = self.make(u.HorizontalBox)
        self.buttons = []
        for title, width, action in (
            ("截图   F9", 112, shot),
            ("截图并复制", 136, self.copy_shot),
            ("打开目录   F10", 156, self.open_directory),
            ("自由漫游   Tab", 164, toggle),
        ):
            button = self.make(u.Button)
            button.set_editor_property("is_focusable", False)
            button.set_cursor(u.MouseCursor.HAND)
            button.set_background_color(u.LinearColor(.028, .245, .21, 1) if action == toggle
                                        else u.LinearColor(.042, .078, .093, 1))
            button.set_content(self.label(title, 13))
            button.on_clicked.add_callable(action)
            self.buttons.append(button)
            cell = self.make(u.SizeBox)
            cell.set_width_override(width)
            cell.set_height_override(42)
            cell.set_content(button)
            row.add_child_to_horizontal_box(cell).set_padding(u.Margin(3, 0, 3, 0))
        bar = self.panel(row)
        self.attach(bar, 612, 60, 31)
        return bar

    def set_cursor(self, visible):
        if self.cursor == visible:
            return
        self.cursor = visible
        pc = self.pc
        pc.show_mouse_cursor = visible
        pc.set_ignore_look_input(visible)
        pc.set_ignore_move_input(visible)
        if visible:
            pawn = u.GameplayStatics.get_player_pawn(pc, 0)
            movement = pawn.get_component_by_class(u.PawnMovementComponent) if pawn else None
            if movement:
                movement.stop_movement_immediately()
            u.WidgetLibrary.set_input_mode_game_and_ui_ex(pc, None, u.MouseLockMode.DO_NOT_LOCK, False, True)
            self.toolbar.set_visibility(u.SlateVisibility.VISIBLE)
            self.toast.set_visibility(u.SlateVisibility.COLLAPSED)
        else:
            self.toolbar.set_visibility(u.SlateVisibility.COLLAPSED)
            u.WidgetLibrary.set_input_mode_game_only(pc, True)
            self.notify("WASD 移动    Q / E 升降    Tab 显示鼠标    F9 截图", 4)
        u.log(f"HHUC_ROAM cursor={pc.show_mouse_cursor} look_locked={pc.is_look_input_ignored()} "
              f"move_locked={pc.is_move_input_ignored()} level={self.level}")

    def watch(self):
        if self.tick_handle is None:
            self.tick_handle = u.register_slate_post_tick_callback(self.tick)

    def notify(self, text, seconds=3):
        self.until = monotonic() + seconds
        self.message.set_text(text)
        self.toast.set_visibility(u.SlateVisibility.HIT_TEST_INVISIBLE)
        self.watch()
        u.log("HHUC_ROAM " + text)

    def open_directory(self):
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            os.startfile(str(self.directory))
        except OSError:
            self.notify("无法打开截图目录，请检查磁盘连接")

    def copy_shot(self):
        self.capture(copy=True)

    def capture(self, copy=False):
        if self.pending or self.copy_process:
            self.notify("正在保存上一张截图，请稍候", 1)
            return
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
        except OSError:
            self.notify("截图目录不可用，请检查磁盘连接")
            return
        path = self.directory / f"HHUC_{self.level}_{datetime.now():%Y%m%d_%H%M%S_%f}.png"
        self.pending = (path, copy, monotonic() + 10)
        # The native viewport shot excludes Slate, including this toolbar.
        u.SystemLibrary.execute_console_command(self.pc, f'shot filename="{path.as_posix()}" -nosuffix', self.pc)
        self.watch()

    def tick(self, delta):
        now = monotonic()
        if self.pending:
            path, copy, deadline = self.pending
            if self.complete_png(path):
                self.pending = None
                u.log("HHUC_ROAM saved " + str(path))
                if copy:
                    try:
                        helper = Path(os.environ["HHUC_SCRIPT"]) / "CopyScreenshot.ps1"
                        self.copy_process = subprocess.Popen(
                            ["powershell.exe", "-NoProfile", "-NonInteractive", "-STA", "-File", str(helper), str(path)],
                            creationflags=subprocess.CREATE_NO_WINDOW)
                    except (KeyError, OSError):
                        self.notify("已保存，复制失败。按 F10 打开截图目录")
                else:
                    self.notify("截图已保存    F10 打开截图目录", 4)
            elif now > deadline:
                self.pending = None
                self.notify("截图未保存，请检查磁盘空间或目录权限")
        if self.copy_process is not None:
            result = self.copy_process.poll()
            if result is not None:
                self.copy_process = None
                self.notify("截图已保存并复制    Ctrl + V 粘贴" if result == 0
                            else "已保存，复制失败。按 F10 打开截图目录", 4)
        if now >= self.until:
            self.toast.set_visibility(u.SlateVisibility.COLLAPSED)
            if not self.pending and not self.copy_process:
                u.unregister_slate_post_tick_callback(self.tick_handle)
                self.tick_handle = None

    @staticmethod
    def complete_png(path):
        # A file can exist while UE is still writing the image.
        try:
            with path.open("rb") as stream:
                stream.seek(-8, 2)
                return stream.read(8) == b"IEND\xaeB`\x82"
        except OSError:
            return False
