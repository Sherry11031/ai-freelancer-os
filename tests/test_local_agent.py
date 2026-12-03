import unittest
from local_agent import Page, validate
class Tests(unittest.TestCase):
    def test_parser(self):
        p=Page(); p.feed('<title>Example</title><h1>Hello</h1><img src="a"><img alt="">')
        self.assertEqual((p.title,p.h1,p.images,p.missing_alt),("Example",1,2,1))
    def test_private(self):
        with self.assertRaises(ValueError): validate("http://127.0.0.1")
    def test_scheme(self):
        with self.assertRaises(ValueError): validate("file:///etc/passwd")
