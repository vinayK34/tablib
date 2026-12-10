"""Regression tests for importing HTML tables nested inside cells (#771)."""
import unittest

import tablib


class HTMLNestedTableImportTests(unittest.TestCase):
    nested_two_rows = (
        '<table><thead><tr><th>Name</th><th>Details</th></tr></thead>'
        '<tr><td>A</td><td>before <table id="inner">'
        '<tr><td>one</td></tr><tr><td>two</td></tr>'
        '</table> after</td></tr><tr><td>B</td><td>end</td></tr></table>'
    )

    def test_nested_table_two_inner_rows(self):
        """The issue's case: used to raise InvalidDimensions."""
        dataset = tablib.import_set(self.nested_two_rows, format='html')
        self.assertEqual(['Name', 'Details'], dataset.headers)
        self.assertEqual(
            [('A', 'before onetwo after'), ('B', 'end')], dataset[:]
        )

    def test_nested_table_one_inner_row(self):
        """The inner </table> used to end the import before row B."""
        html = (
            '<table><thead><tr><th>Name</th><th>Details</th></tr></thead>'
            '<tr><td>A</td><td>before <table><tr><td>one</td></tr>'
            '</table> after</td></tr><tr><td>B</td><td>end</td></tr></table>'
        )
        dataset = tablib.import_set(html, format='html')
        self.assertEqual(
            [('A', 'before one after'), ('B', 'end')], dataset[:]
        )

    def test_doubly_nested_table(self):
        html = (
            '<table><tr><td>A</td><td>x<table><tr><td>y<table><tr><td>z</td>'
            '</tr></table></td></tr><tr><td>w</td></tr></table></td></tr>'
            '<tr><td>B</td><td>end</td></tr></table>'
        )
        dataset = tablib.import_set(html, format='html')
        self.assertEqual([('A', 'xyzw'), ('B', 'end')], dataset[:])

    def test_inner_table_selected_by_id(self):
        dataset = tablib.import_set(
            self.nested_two_rows, format='html', table_id='inner'
        )
        self.assertEqual([('one',), ('two',)], dataset[:])

    def test_flat_table_unchanged(self):
        html = (
            '<table><thead><tr><th>a</th><th>b</th></tr></thead>'
            '<tr><td>1</td><td>2</td></tr><tr><td>3</td><td>4</td></tr></table>'
        )
        dataset = tablib.import_set(html, format='html')
        self.assertEqual(['a', 'b'], dataset.headers)
        self.assertEqual([('1', '2'), ('3', '4')], dataset[:])


if __name__ == '__main__':
    unittest.main()
