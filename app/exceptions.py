class SecureTaskManagerError(Exception):
    """
     Based Exception for Secure Task Manager
     All custom exceptions should inherit from this
    """
    pass


class TaskNotFoundError(SecureTaskManagerError):
    """Raised when a task is not found."""
    pass


class InvalidTaskDataError(SecureTaskManagerError):
    """Raised when task input data is invalid."""
    pass


class StorageError(SecureTaskManagerError):
    """Raised when there is a problem with task storage."""
    pass
