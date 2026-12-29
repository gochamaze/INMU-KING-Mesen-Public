"""Synthetic tests. No production inputs needed."""
import unittest
import numpy as np
from tile_codec import attr, pack, patterns
from encode_pages import pages


class Tests(unittest.TestCase):
    def test_planes(self):
        bank = bytearray(4096)
        bank[0],bank[8] = 192,160
        self.assertEqual(patterns(bank)[0,0,:4].tolist(),[3,1,2,0])
        with self.assertRaises(ValueError):
            patterns(b'')

    def test_attributes(self):
        seed = np.full(1024,255,'u1')
        q = np.random.default_rng(5).integers(4,size=(15,16),dtype='u1')
        data = pack(seed,q)
        np.testing.assert_array_equal(attr(data),q)
        self.assertTrue((data[:960]==255).all())
        self.assertTrue((data[-8:]>>4==15).all())
        self.assertTrue((seed==255).all())
        with self.assertRaises(ValueError):
            pack(seed,q+4)

    def test_cut_and_sequence(self):
        bank = bytearray(4096)
        bank[16:24] = bytes([255])*8
        rgb = np.zeros((3,90,160,3),'u1')
        rgb[1:] = 255
        levels = [[0]*3,[230]*3,[130]*3,[60]*3]
        data = np.stack(list(pages(rgb,bank,levels)))
        self.assertEqual(data.shape,(3,1024))
        self.assertTrue((data[0,:960]==0).all())
        self.assertTrue((data[1:,:960]==1).all())
        np.testing.assert_array_equal(data[1],data[2])


if __name__=='__main__':
    unittest.main()
