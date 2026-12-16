"""Bộ kiểm thử bổ sung do AI tạo để tham khảo; không phải bài tự viết AI-0."""
import pytest
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong, dem_luot


def test_queue_empty_and_reuse():
    q = LinkedQueue()
    with pytest.raises(IndexError, match='hàng đợi rỗng'):
        q.dequeue()
    q.enqueue('A')
    assert q.dequeue() == 'A'
    assert q.head is q.tail is None
    q.enqueue('B')
    assert q.peek() == 'B' and q.size() == 1


def test_queue_remove_first_match_and_tail():
    q = LinkedQueue()
    for x in ['A', 'B', 'A', 'C']:
        q.enqueue(x)
    assert q.roi_hang('A')
    assert q.to_list() == ['B', 'A', 'C']
    assert q.roi_hang('C') and q.tail.value == 'A'
    assert not q.roi_hang('X')
    assert q.roi_hang('B') and q.roi_hang('A')
    assert q.head is q.tail is None and q.size() == 0


def test_stack_empty_and_clear():
    s = LinkedStack()
    with pytest.raises(IndexError, match='ngăn xếp rỗng'):
        s.peek()
    with pytest.raises(IndexError):
        s.pop()
    s.push(1)
    s.push(2)
    s.clear()
    assert s.size() == 0 and s.is_empty()


def test_lich_redo_cancel_and_new_action():
    l = LichSac()
    assert l.hoan_tac() is None and l.lam_lai() is None
    for x in ['A', 'B', 'C']:
        l.dat_lich(x)
    assert l.huy_lich('B')
    assert l.hoan_tac() == 'B' and l.ds_lich == ['A','B','C']
    assert l.lam_lai() == 'B' and l.ds_lich == ['A','C']
    l.hoan_tac()
    with pytest.raises(ValueError):
        l.dat_lich('B')
    assert l.huy_lich('X') is False
    assert l.lam_lai() == 'B'
    l.hoan_tac()
    l.dat_lich('D')
    assert l.lam_lai() is None


def test_tram_fairness_recent_duplicate():
    t = TramSac()
    for i in range(1, 6):
        t.xe_den(f'51K-{i:03d}.00', '10')
    t.xe_den('30A-001.00', '20')
    with pytest.raises(ValueError, match='Xe đã có trong hàng chờ'):
        t.xe_den('51k-001.00', '50')
    expected = ['51K-001.00','51K-002.00','51K-003.00','30A-001.00','51K-004.00','51K-005.00']
    assert [t.goi_xe() for _ in range(6)] == expected
    assert list(t.gan_day) == expected[-5:]
    assert t.so_xe_cho() == (0, 0)


@pytest.mark.parametrize('kwh,expected', [(0,0),(10,35000),(11,39000),(30,115000),(31,119500)])
def test_tien_boundaries(kwh, expected):
    assert tien_sac(kwh) == expected


def test_stats_no_mutation():
    ds = [{'trang_thai':'xong'}, {'trang_thai':'xong'}, {'trang_thai':'dang_sac'}]
    old = ds.copy()
    assert bo_phien_xong(ds) == [ds[-1]] and ds == old
    assert dem_luot(['B','A','B']) == [('B',2),('A',1)]
