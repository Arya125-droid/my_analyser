from modules.clean import auto_clean, encode_categorical
from modules.ingest import load_data
from modules.stats import detect_outlier, overview
from modules.visualise import plot_dual_axis, plot

class DataEngine:
    def __init__(self, source=None):
        self.df = None
        if source is not None:
            self.load(source)

    def load(self, source, **kwargs):
        self.df = load_data(source, **kwargs)
        return self

    def auto_clean(self, drop_duplicates=True, fill_na_strategy="median"):
        self.df = auto_clean(self.df, drop_duplicates, fill_na_strategy)
        return self

    def encode_categorical(self, max_onehot_cardinality=5):
        self.df = encode_categorical(self.df, max_onehot_cardinality)
        return self

    def overview(self):
        return overview(self.df)

    def detect_outlier(self, method="iqr", upper_q=0.75, lower_q=0.25, threshold=1.5):
        return detect_outlier(self.df, method, upper_q, lower_q, threshold)

    def plot(
        self, kind="auto", x=None, y=None, target=None, x_size=10, y_size=6, title=None
    ):
        plot(self.df, kind, x, y, target, x_size, y_size)

    def plot_dual_axis(
        self, x, y1, y2, y1_kind="line", y2_kind="line", x_size=12, y_size=7, title=None
    ):
        plot_dual_axis(self.df, x, y1, y2, y1_kind, y2_kind, x_size, y_size, title)
