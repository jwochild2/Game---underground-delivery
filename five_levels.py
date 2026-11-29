from pathlib import Path
import tkinter as tk

from window import CourierWindow

LAST_FLOOR = 5


class FiveLevelWindow(CourierWindow):
    def draw(self):
        # При первом запуске эта картинка ещё не загружена.
        if not hasattr(self, "victory_photo"):
            self.victory_photo = tk.PhotoImage(file=str(Path(__file__).with_name("victory.png")))

        # Номер этажа увеличивается только после всех доставок и возврата к лифту.
        if self.game.floor <= LAST_FLOOR:
            super().draw()
            self.title.configure(text=f"Подземная доставка   /   Этаж {self.game.floor} из {LAST_FLOOR}")
            return

        self.game.status = "won"
        self.title.configure(text="Все 5 этажей пройдены!")
        self.stats.configure(text=f"Итоговые очки: {self.game.score}")
        self.message.configure(text="Все посылки доставлены.")
        self.controls.configure(text="Q — выход")
        self.board.delete("all")
        self.board.create_image(305, 179, image=self.victory_photo)


if __name__ == "__main__":
    root = tk.Tk()
    FiveLevelWindow(root)
    root.mainloop()
