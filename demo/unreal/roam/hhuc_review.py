"""Offscreen DX12 checks. Capture the actual game world using the roam bookmarks."""
import os
from pathlib import Path
from time import monotonic
import unreal as u
from hhuc_roam import views,teleport,Tour,SquareSeasons

_review=None


def start():
    global _review
    for world in u.ObjectIterator(u.World):
        if not world.get_path_name().startswith('/Game/HHUC/Maps/Campus'):
            continue
        pc=u.GameplayStatics.get_player_controller(world,0)
        if pc:
            _review=Review(pc)
            return
    raise RuntimeError('Campus world not loaded')


class Review:
    def __init__(self,pc):
        self.pc=pc
        self.directory=Path(os.environ['HHUC_REVIEW'])
        self.queue=os.environ['HHUC_VIEWS'].split(',')
        self.views=views()
        self.seasons=SquareSeasons(pc)
        self.season=1.
        self.frames=10
        self.current=None
        self.handle=u.register_slate_post_tick_callback(self.tick)

    def run(self,command):
        u.SystemLibrary.execute_console_command(self.pc,command,self.pc)

    def tick(self,delta):
        if self.frames:
            self.frames-=1
            return
        if self.current:
            if self.waiting:
                if not Tour.complete_png(self.file):
                    if monotonic()>self.deadline:
                        u.log_error('HHUC failed '+str(self.file))
                        self.run('quit')
                    return
                self.file.replace(self.directory/(self.current+'.png'))
                u.log('HHUC reviewed '+self.current)
                self.current=None
            else:
                self.file=self.directory/(self.current+'_pending.png')
                self.run('shot filename="'+self.file.as_posix()+'" -nosuffix')
                self.waiting=True
                self.deadline=monotonic()+35
                return
        if not self.queue:
            u.unregister_slate_post_tick_callback(self.handle)
            self.run('quit')
            return
        self.current=self.queue.pop(0)
        key=self.current.split('--')[-1]
        # Gallery shots show the spring walk. Restore summer on leaving it.
        season=.12 if key=='sakura' else 1.
        if self.season!=season:
            self.seasons.apply(season)
            self.season=season
        teleport(self.pc,self.views[key]['pose'])
        self.frames=108
        self.waiting=False
