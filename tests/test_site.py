import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class StudentManagementSiteTests(unittest.TestCase):
    def test_required_files_exist(self):
        for filename in ("index.html", "style.css", "app.js", "Dockerfile", "Jenkinsfile"):
            with self.subTest(filename=filename):
                self.assertTrue((ROOT / filename).is_file())

    def test_html_links_css_and_javascript(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="style.css"', html)
        self.assertIn('src="app.js"', html)

    def test_student_features_exist(self):
        js = (ROOT / "app.js").read_text(encoding="utf-8")
        self.assertIn("localStorage", js)
        self.assertIn("students.push", js)
        self.assertIn("students.filter", js)
        self.assertIn("Student added successfully.", js)

if __name__ == "__main__":
    unittest.main()
