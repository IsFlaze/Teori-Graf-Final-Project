"""Knight's Tour solver and graphical route display (8 x 8)."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

BOARD_SIZE = 8
MOVES = ((2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1))


def solve_tour(start_x: int, start_y: int, closed: bool) -> list[tuple[int, int]] | None:
    """Return a tour as zero-based (column, row) coordinates, or None."""
    board = [[False] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    path: list[tuple[int, int]] = []

    def valid(x: int, y: int) -> bool:
        return 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE and not board[y][x]

    def search(x: int, y: int) -> bool:
        board[y][x] = True
        path.append((x, y))

        if len(path) == BOARD_SIZE * BOARD_SIZE:
            if not closed or any((x + dx, y + dy) == (start_x, start_y) for dx, dy in MOVES):
                return True
            board[y][x] = False
            path.pop()
            return False

        candidates = []
        for dx, dy in MOVES:
            nx, ny = x + dx, y + dy
            if valid(nx, ny):
                onward = sum(valid(nx + mx, ny + my) for mx, my in MOVES)
                candidates.append((onward, nx, ny))
        # Warnsdorff ordering, with coordinates as deterministic tie breakers.
        candidates.sort()

        for _, nx, ny in candidates:
            if search(nx, ny):
                return True

        board[y][x] = False
        path.pop()
        return False

    return path.copy() if search(start_x, start_y) else None


def draw_tour(path: list[tuple[int, int]], closed: bool) -> None:
    """Show and save a chessboard annotated with the numbered tour and route."""
    fig, ax = plt.subplots(figsize=(10, 9))
    colors = ("#f2d6a2", "#bd7846")
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            ax.add_patch(Rectangle((col, row), 1, 1,
                                   facecolor=colors[(row + col) % 2], edgecolor="white"))

    # Draw the route first, so step labels remain readable above it.
    route = path + ([path[0]] if closed else [])
    for index in range(len(route) - 1):
        x0, y0 = route[index]
        x1, y1 = route[index + 1]
        ax.annotate("", xy=(x1 + 0.5, y1 + 0.5), xytext=(x0 + 0.5, y0 + 0.5),
                    arrowprops={"arrowstyle": "->", "color": "#174a7e", "lw": 1.15,
                                "alpha": 0.78, "connectionstyle": "arc3,rad=0.08"},
                    zorder=2)

    for step, (col, row) in enumerate(path, start=1):
        ax.text(col + 0.5, row + 0.5, str(step), ha="center", va="center",
                fontsize=8, color="#111111", weight="bold", zorder=3,
                bbox={"boxstyle": "circle,pad=0.25", "facecolor": "white", "alpha": 0.78,
                      "edgecolor": "none"})
    sx, sy = path[0]
    ex, ey = path[-1]
    ax.scatter([sx + 0.5], [sy + 0.5], s=150, facecolors="none", edgecolors="#16803c",
               linewidths=2.5, zorder=4, label="Mulai")
    ax.scatter([ex + 0.5], [ey + 0.5], s=170, marker="*", color="#c62828",
               edgecolors="white", linewidths=0.7, zorder=4, label="Selesai")

    ax.set_xlim(0, BOARD_SIZE)
    ax.set_ylim(0, BOARD_SIZE)
    ax.set_aspect("equal")
    ax.set_xticks([i + 0.5 for i in range(BOARD_SIZE)], labels=list("ABCDEFGH"))
    ax.set_yticks([i + 0.5 for i in range(BOARD_SIZE)], labels=[str(i) for i in range(1, 9)])
    ax.tick_params(length=0, labelsize=11)
    ax.set_title("Knight's Tour — " + ("Closed Tour" if closed else "Open Tour"),
                 fontsize=16, pad=16, weight="bold")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=2, frameon=False)
    for spine in ax.spines.values():
        spine.set_linewidth(1.5)
    fig.tight_layout()
    output = "knights_tour_closed.png" if closed else "knights_tour_open.png"
    fig.savefig(output, dpi=200, bbox_inches="tight")
    print(f"Gambar rute disimpan ke: {output}")
    plt.show()


def main() -> None:
    print("=" * 58)
    print("       PROGRAM KNIGHT'S TOUR (PAPAN 8 x 8)")
    print("=" * 58)
    try:
        start_x = int(input("Kolom awal (1-8): ")) - 1
        start_y = int(input("Baris awal (1-8): ")) - 1
        if not (0 <= start_x < BOARD_SIZE and 0 <= start_y < BOARD_SIZE):
            raise ValueError("Posisi awal harus berada pada rentang 1 sampai 8.")
        tour_type = input("Jenis tour: 1 = Open, 2 = Closed: ").strip()
        if tour_type not in {"1", "2"}:
            raise ValueError("Pilihan tour harus 1 atau 2.")
    except ValueError as error:
        print(f"Input tidak valid: {error}")
        return

    closed = tour_type == "2"
    path = solve_tour(start_x, start_y, closed)
    if path is None:
        print("Tidak ditemukan rute untuk pilihan tersebut.")
        return

    print(f"Rute ditemukan: {len(path)} kotak dikunjungi.")
    print("Koordinat langkah (kolom, baris), indeks 1-8:")
    print(" -> ".join(f"({x + 1},{y + 1})" for x, y in path))
    if closed:
        print(f"Closed tour: langkah terakhir kembali ke ({start_x + 1},{start_y + 1}).")
    draw_tour(path, closed)


if __name__ == "__main__":
    main()
