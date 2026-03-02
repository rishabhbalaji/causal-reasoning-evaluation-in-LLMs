# extraction/exceptions.py

class QuestionNotFoundError(Exception):
    pass


class DuplicateIDError(Exception):
    pass


class ArtefactExistsError(Exception):
    pass


class DatasetSchemaError(Exception):
    pass
