
import unittest
from main import Queue, PrintTask, Printer


class TestQueue(unittest.TestCase):

    def test_fifo(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)

        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(q.dequeue(), 2)

    def test_empty_queue(self):
        q = Queue()
        self.assertTrue(q.is_empty())


class TestPrintTask(unittest.TestCase):

    def test_invalid_pages(self):
        with self.assertRaises(ValueError):
            PrintTask(1, 0, 0)


class TestPrinter(unittest.TestCase):

    def test_printer_busy(self):
        printer = Printer(10)
        task = PrintTask(1, 5, 0)

        printer.start_next(task)

        self.assertTrue(printer.busy())


if __name__ == "__main__":
    unittest.main()
