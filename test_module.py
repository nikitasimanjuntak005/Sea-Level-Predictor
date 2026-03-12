import unittest
import sea_level_predictor
import matplotlib.pyplot as plt

class SeaLevelPredictorTestCase(unittest.TestCase):

    def test_plot_labels(self):
        ax = sea_level_predictor.draw_plot()

        self.assertEqual(ax.get_xlabel(), "Year")
        self.assertEqual(ax.get_ylabel(), "Sea Level (inches)")
        self.assertEqual(ax.get_title(), "Rise in Sea Level")

    def test_lines(self):
        ax = sea_level_predictor.draw_plot()
        lines = ax.get_lines()

        # harus ada 2 garis regresi
        self.assertEqual(len(lines), 2)

    def test_scatter(self):
        ax = sea_level_predictor.draw_plot()

        # cek scatter plot
        collections = ax.collections
        self.assertTrue(len(collections) > 0)


if __name__ == "__main__":
    unittest.main()