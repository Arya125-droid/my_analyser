class DataAnalyzerError(Exception):
    pass

class DataIngestionError(DataAnalyzerError):
    pass

class DataCleaningError(DataAnalyzerError):
    pass

class ColumnNotFoundError(DataAnalyzerError):
    def __init__(self, column_name, available_columns):
        self.column_name = column_name
        self.available_columns = list(available_columns)
        message = f"Column '{column_name}' not found. Available columns: {self.available_columns}"
        super().__init__(message)

class VisualizationError(DataAnalyzerError):
    pass
