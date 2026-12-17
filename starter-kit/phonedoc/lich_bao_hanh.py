
class ArrayStack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichBaoHanh:
    def __init__(self):
        self.ds_bao_hanh = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def _xoa_lam_lai(self):
        self._lam_lai = ArrayStack()

    def dat_bao_hanh(self, ma_bao_hanh):
        self.ds_bao_hanh.append(ma_bao_hanh)

        self._lich_su.push(("dat", ma_bao_hanh))

        self._xoa_lam_lai()

    def huy_bao_hanh(self, ma_bao_hanh):
        try:
            vi_tri = self.ds_bao_hanh.index(ma_bao_hanh)
        except ValueError:
            return False

        self.ds_bao_hanh.pop(vi_tri)

        self._lich_su.push(
            ("huy", ma_bao_hanh, vi_tri)
        )

        self._xoa_lam_lai()

        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()

        loai = thao_tac[0]
        ma_bao_hanh = thao_tac[1]

        if loai == "dat":

            # Xóa lần xuất hiện cuối cùng
            for i in range(
                len(self.ds_bao_hanh) - 1, -1, -1
            ):
                if self.ds_bao_hanh[i] == ma_bao_hanh:
                    self.ds_bao_hanh.pop(i)
                    break

        else:

            vi_tri = thao_tac[2]

            self.ds_bao_hanh.insert(
                vi_tri, ma_bao_hanh
            )

        self._lam_lai.push(thao_tac)

        return ma_bao_hanh

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()

        loai = thao_tac[0]
        ma_bao_hanh = thao_tac[1]

        if loai == "dat":

            self.ds_bao_hanh.append(ma_bao_hanh)

        else:

            vi_tri = thao_tac[2]

            if (
                vi_tri < len(self.ds_bao_hanh)
                and self.ds_bao_hanh[vi_tri] == ma_bao_hanh
            ):
                self.ds_bao_hanh.pop(vi_tri)
            else:
                try:
                    self.ds_bao_hanh.remove(ma_bao_hanh)
                except ValueError:
                    pass

        self._lich_su.push(thao_tac)

        return ma_bao_hanh
