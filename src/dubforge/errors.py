class DubForgeError(Exception):
    """Expected application failure."""

class ValidationError(DubForgeError):
    pass

class MediaError(DubForgeError):
    pass

class ProviderError(DubForgeError):
    pass
