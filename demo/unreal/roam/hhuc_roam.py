"""Mouse and screenshots for the UE 5.9 editor's standalone (-game) tour."""
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
from time import monotonic

import unreal as u


_tour = None
_last_key = {}


def key(action):
    """A debug binding can repeat once per frame while the key is held."""
    now = monotonic()
    gap = now - _last_key.get(action, -10)
    _last_key[action] = now
    # Rendering the PNG can stall a frame, so measure the next repeat
    # against completion as well as the original keypress.
    if gap > (.75 if action in ('shot','folder') else .38):
        {'places': places, 'toggle': toggle, 'shot': shot, 'folder': folder}[action]()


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


def places():
    tour=start()
    if tour and tour.campus:
        tour.toggle_places()


def views():
    return json.loads(Path(__file__).with_name('CampusViews.json').read_text(encoding='utf8'))


def teleport(pc, pose):
    x,y,z,pitch,yaw,fov=pose
    for cmd in (f'BugItGo {x} {y} {z} {pitch} {yaw} 0',f'FOV {fov}'):
        u.SystemLibrary.execute_console_command(pc,cmd,pc)


def shot():
    tour = start()
    if tour:
        tour.capture()


def folder():
    tour = start()
    if tour:
        tour.open_directory()


class SquareSeasons:
    """Override only the registered foliage slots, never the shared campus foliage."""
    grove_windows = {
        'White': (.015,.146), 'WhiteLate': (.055,.186),
        'Pink': (.067,.211), 'PinkLate': (.103,.246),
        'Litter': (.093,.268), 'Violets': (.017,.43),
    }
    choices = ((1., '夏叶'), (1.7, '夏末黄花'), (2.08, '初秋蒴果'),
               (2.38, '深秋变色'), (2.68, '若水路 · 晚秋疏叶'), (3., '冬枝'), (3.82, '冬末梅花'),
               (0., '春芽与草花'), (.06, '醉花樱 · 白花盛开'),
               (.12, '醉花樱 · 樱花与海棠'), (.17, '紫藤花期'), (.42, '暮春 · 石楠花推定'))

    def __init__(self, pc):
        self.pc = pc
        self.current = 0
        self.overrides = {}
        self.herbs = {}
        self.planes = {}
        self.grove = {}

    # Same leaf cohorts as the Blender prototypes in avenues/photo/plane_seasons.
    plane_phases = ((.206,2.195,2.455), (.041,1.970,2.734),
                    (.098,2.051,2.638), (.159,2.135,2.570),
                    (.127,1.944,2.797), (.084,2.113,2.510),
                    (.025,1.927,2.703), (.184,2.026,2.661))

    def bind_planes(self):
        from hashlib import sha1
        pigments = {'MI_'+sha1(('若水路 · 梧桐叶色 %02d' % i).encode('utf8')).hexdigest()[:14]: i
                    for i in range(len(self.plane_phases))}
        for actor in u.GameplayStatics.get_all_actors_with_tag(self.pc, 'HHUC_AvenueCrown'):
            comp = actor.get_component_by_class(u.InstancedStaticMeshComponent)
            for slot, parent in enumerate(comp.get_materials()):
                phase = pigments.get(parent.get_name()) if parent else None
                if phase is None:
                    continue
                if phase not in self.planes:
                    self.planes[phase] = comp.create_dynamic_material_instance(slot, parent)
                else:
                    comp.set_material(slot, self.planes[phase])
        u.log('HHUC avenue seasons bound '+str(len(self.planes)))

    def bind(self):
        from hashlib import sha1
        self.bind_planes()
        roles = {}
        for wave in self.grove_windows:
            self.grove[wave] = u.GameplayStatics.get_all_actors_with_tag(self.pc, 'HHUC_Grove_'+wave)
        for habit in 'PDMCEKLQYJB':
            for phase in ('0123' if habit in 'KL' else '01'):
                label = '若水树物候 · ' + habit + phase
                roles['MI_' + sha1(label.encode('utf8')).hexdigest()[:14]] = habit + phase
        for habit, count in zip('AVHTPGRWFSI', (8, 5, 3, 3, 4, 6, 8, 7, 6, 4, 4)):
            for i in range(count):
                slot = habit + str(i)
                name = '若水草花 · ' + slot
                roles['MI_' + sha1(name.encode('utf8')).hexdigest()[:14]] = 'herb' + slot
        for actor in u.GameplayStatics.get_all_actors_with_tag(self.pc, 'HHUC_Single'):
            if not isinstance(actor, u.StaticMeshActor):
                continue
            comp = actor.static_mesh_component
            for slot, parent in enumerate(comp.get_materials()):
                role = roles.get(parent.get_name()) if parent else None
                if not role:
                    continue
                group = self.overrides
                if role.startswith('herb'):
                    group, role = self.herbs, role[4:]
                if role not in group:
                    group[role] = comp.create_dynamic_material_instance(slot, parent)
                else:
                    comp.set_material(slot, group[role])
        u.log('HHUC square seasons bound ' + str(len(self.overrides)))
        u.log('HHUC meadow seasons bound ' + str(len(self.herbs)))

    def apply(self, value):
        if not self.overrides:
            self.bind()
        for index, mi in self.planes.items():
            bud, onset, drop = self.plane_phases[index]
            green = max(0.,min(1.,(.60-value)*2.65))
            yellow = max(0.,min(1.,(value-onset)*3.52))
            mi.set_scalar_parameter_value('LeafCoverage',float(bud <= value <= drop))
            mi.set_scalar_parameter_value('LeafTurn',yellow)
            mi.set_scalar_parameter_value('LeafBud',green)
            mi.set_scalar_parameter_value('LeafBackWeight',.47*(1-max(green,yellow)))
        for wave, actors in self.grove.items():
            start, end = self.grove_windows[wave]
            for actor in actors:
                actor.set_actor_hidden_in_game(not (start <= value < end))
        for (habit, phase), mi in self.overrides.items():
            full = 1.
            change = 0.
            if phase in '01':
                onset = (2.15 if habit in 'KL' else 1.97 if habit == 'M' else 1.86) + int(phase)*.13
                change = min(1., (value-onset)*2.65, (3.45-value)*3.)
                if habit not in 'CE':
                    end = {'M':2.68, 'Q':2.36, 'Y':2.46}.get(habit,2.52) + int(phase)*.19
                    spring = value if value < 3 else value-4.
                    bud = {'J':-.48, 'B':-.37}.get(habit,.20) + int(phase)*(.22 if habit in 'JB' else .42)
                    full = min(1., (end-value)*4. if value < 3 else 1., spring*3+bud)
            elif phase == '2':
                full = min(1., (value-1.33)*4., (2.02-value)*5.)
            else:
                full = min(1., (value-1.73)*5., (2.6-value)*4.)
            mi.set_scalar_parameter_value('LeafTurn', max(0., change))
            mi.set_scalar_parameter_value('LeafCoverage', max(0., full))
        spring = value if value < 3. else value - 4.
        coverage = {
            'R': min((spring+.46)*9., (.055-spring)*11.),
            'W': min((spring-.025)*12., (.37-spring)*11.),
            'F': min((spring-.015)*5., (2.69-value)*4.),
            'S': min((spring+.035)*8., (.63-spring)*6.),
            'I': min((spring-.24)*13., (.61-spring)*11.),
            'A': min((value-1.91)*8., (2.58-value)*6.),
            'V': min((spring+.12)*9., (.47-spring)*6.),
            'H': min((spring+.08)*10., (.82-spring)*5.),
            'T': min((value-.46)*5., (1.41-value)*5.),
            'P': min((value-1.34)*4., (2.33-value)*6.),
            'G': min((spring+.18)*6., (2.79-spring)*5.),
        }
        for role, mi in self.herbs.items():
            mi.set_scalar_parameter_value('FlowerCoverage', max(0., min(1., coverage[role[0]])))
        return len(self.overrides)

    def next(self):
        self.current = (self.current+1) % len(self.choices)
        value, label = self.choices[self.current]
        return label if self.apply(value) else '请更新校园地图'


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
        self.campus = level.startswith('Campus')
        self.shortcuts = views() if self.campus else {}
        self.callbacks = []
        self.seasons = SquareSeasons(pc) if self.campus else None
        self.toolbar = self.make_toolbar()
        self.menu = self.make_places() if self.campus else None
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

    def change_season(self):
        self.notify("植被季相    "+self.seasons.next(), 2.5)

    def make_toolbar(self):
        row = self.make(u.HorizontalBox)
        self.buttons = []
        buttons = [("校园地点   F8", 145, places), ("植被季相", 116, self.change_season)] if self.campus else []
        for title, width, action in buttons + [
            ("截图   F9", 112, shot),
            ("截图并复制", 136, self.copy_shot),
            ("打开目录   F10", 156, self.open_directory),
            ("自由漫游   Tab", 164, toggle),
        ]:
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
        self.attach(bar, 885 if self.campus else 612, 60, 31)
        return bar

    def make_places(self):
        table = self.make(u.VerticalBox)
        for i,(key,entry) in enumerate(self.shortcuts.items()):
            if i%6==0:
                row = self.make(u.HorizontalBox)
                table.add_child_to_vertical_box(row)
            button = self.make(u.Button)
            button.set_editor_property("is_focusable",False)
            button.set_cursor(u.MouseCursor.HAND)
            button.set_background_color(u.LinearColor(.023,.211,.177,1) if i%6==0
                                        else u.LinearColor(.042,.078,.093,1))
            button.set_content(self.label(entry['label'],12))
            self.callbacks.append(self.jump_callback(key))
            button.on_clicked.add_callable(self.callbacks[-1])
            self.buttons.append(button)
            cell = self.make(u.SizeBox)
            cell.set_width_override(136)
            cell.set_height_override(37)
            cell.set_content(button)
            row.add_child_to_horizontal_box(cell).set_padding(u.Margin(2,2,2,2))
        scroll = self.make(u.ScrollBox)
        scroll.add_child(table)
        frame = self.make(u.SizeBox)
        frame.set_width_override(858)
        frame.set_height_override(492)
        frame.set_content(scroll)
        menu = self.panel(frame)
        menu.set_visibility(u.SlateVisibility.COLLAPSED)
        self.attach(menu,880,512,100)
        return menu

    def toggle_places(self):
        self.set_cursor(True)
        show = self.menu.get_visibility()==u.SlateVisibility.COLLAPSED
        self.toast.set_visibility(u.SlateVisibility.COLLAPSED)
        self.menu.set_visibility(u.SlateVisibility.VISIBLE if show else u.SlateVisibility.COLLAPSED)
        u.log(f'HHUC_ROAM locations={show}')

    def jump_callback(self,key):
        def go():
            self.jump(key)
        return go

    def jump(self,key):
        entry = self.shortcuts[key]
        teleport(self.pc,entry['pose'])
        self.menu.set_visibility(u.SlateVisibility.COLLAPSED)
        self.notify(entry['label']+'    Tab 自由漫游    F8 校园地点',2.5)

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
            if self.menu:
                self.menu.set_visibility(u.SlateVisibility.COLLAPSED)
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
                _last_key["shot"] = now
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
