from src.core.history import HistoryManager
from src.core.scene import Scene


def test_undo():
    scene = Scene()
    history = HistoryManager(scene)

    scene.add_point(2, 2)
    history.observe(scene)

    restored = history.undo()

    assert restored is not None
    assert len(restored.points) == 0


def test_redo():
    scene = Scene()
    history = HistoryManager(scene)

    scene.add_point(2, 2)
    history.observe(scene)

    history.undo()
    restored = history.redo()

    assert restored is not None
    assert len(restored.points) == 1


def test_branch_after_undo():
    scene = Scene()
    history = HistoryManager(scene)

    scene.add_point(1, 1)
    history.observe(scene)

    scene.add_point(2, 2)
    history.observe(scene)

    restored = history.undo()

    restored.add_point(9, 9)
    history.observe(restored)

    assert history.can_redo is False
