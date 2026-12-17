
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    assert q.roi_hang("BH-333") is True

    assert q.to_list() == [
        "BH-111",
        "BH-222"
    ]

    assert q.size() == 2
    assert q.tail.value == "BH-222"

    q.enqueue("BH-444")

    assert q.to_list() == [
        "BH-111",
        "BH-222",
        "BH-444"
    ]

    assert q.tail.value == "BH-444"


def test_roi_may_dau_hang():
    q = LinkedQueue()

    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    assert q.roi_hang("BH-111") is True

    assert q.to_list() == [
        "BH-222",
        "BH-333"
    ]

    assert q.size() == 2
    assert q.head.value == "BH-222"
