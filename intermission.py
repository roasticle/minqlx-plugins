import minqlx

class intermission(minqlx.Plugin):

    def __init__(self):
        self.add_hook("game_end", self.handle_game_end)

    def handle_game_end(self, *args, **kwargs):
        try:
            for p in self.players():
                if self.db.get_flag(p, "essentials:sounds_enabled", default=True):
                    self.stop_music(p)
                    self.play_sound(self.get_cvar("qlx_intermissionSound"), p)
        except Exception as e:
            self.msg("^1Exception: {}^7".format(e))
