import os
import re
import unittest

class TestKanbanApp(unittest.TestCase):
    def setUp(self):
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.app_dir = os.path.join(self.base_dir, 'app')
        self.html_path = os.path.join(self.app_dir, 'index.html')
        self.css_path = os.path.join(self.app_dir, 'style.css')
        self.js_path = os.path.join(self.app_dir, 'script.js')

    def test_application_files_exist(self):
        """Verify that index.html, style.css, and script.js exist."""
        self.assertTrue(os.path.exists(self.html_path), "index.html is missing")
        self.assertTrue(os.path.exists(self.css_path), "style.css is missing")
        self.assertTrue(os.path.exists(self.js_path), "script.js is missing")

    def test_html_structure_and_columns(self):
        """Verify index.html contains valid HTML5 structure and required Kanban columns."""
        with open(self.html_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        self.assertIn('<!DOCTYPE html>', content)
        self.assertIn('<title>Kanban Task Board', content)
        
        # Check for 3 required columns
        self.assertIn('data-status="todo"', content, "To Do column missing")
        self.assertIn('data-status="in-progress"', content, "In Progress column missing")
        self.assertIn('data-status="done"', content, "Done column missing")
        
        # Check script & style references
        self.assertIn('rel="stylesheet" href="style.css"', content)
        self.assertIn('src="script.js"', content)

    def test_js_features_and_localstorage(self):
        """Verify script.js contains localstorage and drag-and-drop handlers."""
        with open(self.js_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # LocalStorage persistence checks
        self.assertIn('localStorage.getItem', content, "LocalStorage reading missing in JS")
        self.assertIn('localStorage.setItem', content, "LocalStorage writing missing in JS")

        # Drag and Drop handlers checks
        self.assertIn('dragstart', content, "dragstart event listener missing")
        self.assertIn('dragover', content, "dragover event listener missing")
        self.assertIn('drop', content, "drop event listener missing")

        # Core functions checks
        self.assertIn('function renderBoard', content)
        self.assertIn('function saveTaskFromForm', content)
        self.assertIn('function deleteTask', content)

    def test_css_rules_valid(self):
        """Verify style.css contains main component selectors."""
        with open(self.css_path, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn('.kanban-board', content)
        self.assertIn('.kanban-column', content)
        self.assertIn('.task-card', content)
        self.assertIn('.task-list.drag-over', content)

if __name__ == '__main__':
    unittest.main()
