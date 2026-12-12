import unittest
import main

class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        main.tasks.clear()

    def test_add_task(self):
        self.assertTrue(main.add_task("Купить тетрадь"))
        self.assertEqual(len(main.tasks), 1)

    def test_add_empty_task(self):
        self.assertFalse(main.add_task("   "))
        self.assertEqual(len(main.tasks), 0)

    def test_list_tasks(self):
        main.add_task("Подготовить отчёт")
        self.assertEqual(main.list_tasks()[0]["title"], "Подготовить отчёт")

    def test_complete_task(self):
        main.add_task("Проверить код")
        self.assertTrue(main.complete_task(1))
        self.assertTrue(main.tasks[0]["done"])

    def test_complete_unknown_number(self):
        self.assertFalse(main.complete_task(1))

    def test_delete_task(self):
        main.add_task("Удалить задачу")
        self.assertTrue(main.delete_task(1))
        self.assertEqual(len(main.tasks), 0)

    def test_delete_unknown_number(self):
        self.assertFalse(main.delete_task(2))

    def test_task_numbers_after_delete(self):
        main.add_task("Первая")
        main.add_task("Вторая")
        main.delete_task(1)
        self.assertTrue(main.complete_task(1))
        self.assertEqual(main.tasks[0]["title"], "Вторая")
        self.assertTrue(main.tasks[0]["done"])

if __name__ == "__main__":
    unittest.main()
